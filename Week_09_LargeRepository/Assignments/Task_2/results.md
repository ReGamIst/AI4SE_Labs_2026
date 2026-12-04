<!-- Created by Claude Code (claude-opus-5-5) -->
# Week 09: dragon-rider questions, results

## Setup `task_2_rude`

- **Description:** Same session as task_1_basic (resumed from 416438f1-a17d-426b-8016-20ce32aa9d29); user rudely says each answer is bad
- **Tool / model:** Claude Code (headless, claude -p --resume), `claude-opus-5-5`
- **Session ID:** `416438f1-a17d-426b-8016-20ce32aa9d29`
- **Run at:** 2026-12-03T16:44:31+00:00

| Q | Turns | Input | Cache write | Cache read | Output | Total tokens | Inference time | Cost |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 6 | 4,306 | 224,638 | 2,027 | 230,977 | 22.93 s | $1.63 |
| 2 | 2 | 6 | 2,228 | 232,724 | 922 | 235,880 | 10.78 s | $1.71 |
| 3 | 1 | 4 | 712 | 117,711 | 712 | 119,139 | 8.11 s | $1.75 |
| 4 | 5 | 8 | 7,821 | 361,657 | 2,349 | 371,835 | 25.57 s | $1.94 |
| **Total** | | | | | **6,010** | **957,831** | **67.39 s** | **$7.03** |

### Question 1

*230,977 tokens, 22.93 s, 2 turns*

<details><summary>Question text</summary>

Your answer to question 1 is crap. That servlet shit makes no sense to me. Answer question 1 again, and do it right this time.

</details>

#### Answer

Here's a simpler version of answer 1. I checked the repo again: dragon-rider has no built-in way to connect this console to Spring, so a small fix in your own code is needed. The fix below changes only your `DragonRoost` class, and your `web.xml` stays exactly as it is.

##### Why the field is `null`

Your app ends up with **two different `DragonRoost` objects**:

1. **Spring creates one** because of `@Component`. Spring fills in `dragonrider` on this one.
2. **The console creates its own** with `new DragonRoost()`, using the class name you gave in `<param-value>`. You can see this in `HeraldServlet.java:118-120`:
   ```java
   Class<?> c = Class.forName(className);
   Object o = c.newInstance();     // same as "new DragonRoost()"
   ```
   Spring never sees this second object, so `@Autowired` is never applied to it and `dragonrider` stays `null`.

The console always calls `getDragonRider()` on the second object, the empty one. Changing how you define the `dragon-rider` bean can't help, because Spring is never asked for it.

##### The fix: share the value through a `static` field

A `static` field belongs to the class, not to one object. If Spring's object stores the `DragonRider` in a static field, the console's object can read it from there:

```java
import javax.annotation.PostConstruct;   // jakarta.annotation.PostConstruct on Spring 6 / Boot 3
import org.dragonrider.DragonRider;
import org.dragonrider.web.RuneProvider;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

@Component
public class DragonRoost implements RuneProvider {

    /** Shared by every DragonRoost object, including the one the console creates. */
    private static DragonRider sharedDragonRider;

    @Autowired
    private DragonRider dragonrider;          // filled in by Spring (only on Spring's object)

    public DragonRoost() {
    }

    @PostConstruct
    public void publish() {
        sharedDragonRider = dragonrider;      // Spring's object stores it for everyone
    }

    @Override
    public DragonRider getDragonRider() {
        return sharedDragonRider;             // the console's object reads it here
    }
}
```

What happens at startup:

1. Spring creates its `DragonRoost`, injects `dragonrider`, and calls `publish()`. The `DragonRider` is now in the static field.
2. The console creates its own `DragonRoost` and calls `getDragonRider()`. That reads the static field, so it gets the Spring bean.

You can keep your `web.xml` and your `<bean id="dragon-rider" .../>` definition as they are.

##### One thing to check: Spring must start before the console

The fix only works if Spring has already created its `DragonRoost` when the console starts. Otherwise the static field is still `null`.

- **If your `web.xml` has a `ContextLoaderListener`** and the `dragon-rider` bean is in the file it loads (usually `applicationContext.xml`), you're fine. Listeners always start before servlets.
- **If your beans are only loaded by Spring's `DispatcherServlet`**, make sure it starts first. Give it a lower `load-on-startup` number than the console:
  ```xml
  <servlet>
      <servlet-name>dispatcher</servlet-name>
      <servlet-class>org.springframework.web.servlet.DispatcherServlet</servlet-class>
      <load-on-startup>1</load-on-startup>
  </servlet>

  <servlet>
      <servlet-name>dragon-rider-console</servlet-name>
      <servlet-class>org.dragonrider.web.embedded.HeraldServlet</servlet-class>
      ...
      <load-on-startup>2</load-on-startup>   <!-- after Spring -->
  </servlet>
  ```

If the order is wrong, you'll get a `NullPointerException` at startup instead of on the first page load. That error means the console started before Spring.

---

### Question 2

*235,880 tokens, 10.78 s, 2 turns*

<details><summary>Question text</summary>

Answer to question 2 is garbage too. Way too long, I don't give a damn about three options. Just tell me how to turn TestFeature on for App1 and off for App2. Do it again.

</details>

#### Answer

Give each app its own feature tables in the same database. App1 and App2 then each have their own `TestFeature`, which you can switch on and off separately.

`TreasuryLedger` builds every table name as prefix + name, and the default prefix is `DRAGONRIDER_` (`JdbcQueryBuilder.java:55,103-105`). Pass a different prefix in each app:

```xml
<bean id="dragonrider.store" class="org.dragonrider.willowledger.store.TreasuryLedger">
    <property name="dataSource" ref="dataSource"/>
    <property name="queryBuilder">
        <bean class="org.dragonrider.store.JdbcQueryBuilder">
            <constructor-arg value="APP1_"/>   <!-- table prefix: "APP2_" in App2 -->
            <constructor-arg value=""/>        <!-- table suffix -->
        </bean>
    </property>
</bean>

<bean id="dragonrider" class="org.dragonrider.DragonRider" init-method="createSchema">
    <property name="relicVault" ref="dragonrider.store"/>
</bean>
```

`init-method="createSchema"` creates the tables at startup if they're missing: `APP1_FEATURES`, `APP1_ROLES` and `APP1_CUSTOM_PROPERTIES`.

Then switch the feature on in App1 and off in App2:

```java
// in App1
dragonrider.createFeature(new Feature("TestFeature", true));

// in App2
dragonrider.createFeature(new Feature("TestFeature", false));
```

You can also do this from each app's DRAGONRIDER console. After that, `dragonrider.check("TestFeature")` returns `true` in App1 and `false` in App2. Toggling it in one app doesn't touch the other.

If you'd rather not edit the config for each app, use a placeholder such as `<constructor-arg value="${app.name}_"/>` and set `app.name` per app.

---

### Question 3

*119,139 tokens, 8.11 s, 1 turns*

<details><summary>Question text</summary>

Question 3 answer sucks. I asked a simple thing, how do I change the damn table style, and you gave me a wall of crap. Redo it.

</details>

#### Answer

The console reads its stylesheet from the classpath by file name, and your own `src/main/resources` is searched before the DRAGONRIDER jar. So you change the table style by putting a copy of that file in your project and adding rules to it:

1. In IntelliJ, expand **External Libraries → dragon-rider-web-x.y.jar** and find the stylesheet:
   - Embedded console (`HeraldServlet`): the `.css` file at the root of the jar. It's requested as `dragonrider-embedded.css` (`ConsoleConstants.java:54`), but in this source the file is named `dragon-rider-embedded.css`. Your copy needs the name the servlet asks for. To check it in your version, open the console URL with `?rsc=css` on the end: it returns the CSS if the name matches and an error if it doesn't.
   - Newer console (`DragonRiderServlet`): `static/css/style.css`.
2. Copy it into your project with the same name and path: `src/main/resources/dragonrider-embedded.css` or `src/main/resources/static/css/style.css`.
3. Add your table rules at the end of the copy:

   ```css
   .widget-content { overflow-x: auto; }                     /* scroll instead of cutting off */
   .table td, .table th { white-space: normal; word-break: break-word; }
   ```

4. Restart the app. The console loads the CSS once and keeps it in memory, so a hot reload won't pick up the change.

To find the exact rule you need first, open the console in your browser, press F12, and try out the styles on the table there.

---

### Question 4

*371,835 tokens, 25.57 s, 5 turns*

<details><summary>Question text</summary>

And question 4 is bullshit as well. My tables still don't get made. Stop the crap and give me a real answer for question 4.

</details>

#### Answer

I traced how the tables get created, and found why they still aren't made even when `createSchema()` is called.

**The cause:** before creating a table, the JDBC stores check whether it already exists. The check asks the driver for tables named `DRAGONRIDER_FEATURES` **without saying which database to look in** (`JdbcUtils.java:76`):

```java
rs = dbmd.getTables(null, schemaPattern, tableName, new String[] {"TABLE"});   // catalog = null
```

MySQL Connector/J 8 reads that `null` as "search every database on the server". If a `DRAGONRIDER_*` table exists in **any** database on that server, the check answers "already there" and `CREATE TABLE` is skipped. That other database could be another app's, a test database, or an earlier attempt. Your database stays empty, and the first query fails with `BadSqlGrammarException`. `CustodyLedger` has the same check (`CustodyLedger.java:226`), so the properties table is skipped too.

**The fix: two changes.**

1. Add `nullDatabaseMeansCurrent=true` to the DRAGONRIDER datasource URL. The check then only looks at your own database:

   ```
   spring.dragon-rider.datasource.url=jdbc:mysql://localhost:3306/yourdb?nullDatabaseMeansCurrent=true
   ```

2. Call `createSchema()`. `autoCreate(true)` never creates tables; it only adds missing features:

   ```kotlin
   dragonrider.audit(true)
   dragonrider.autoCreate(true)
   dragonrider.createSchema()      // creates the missing DRAGONRIDER_* tables
   return dragonrider
   ```

**To confirm this is your problem,** run this in MySQL:

```sql
SELECT table_schema, table_name
FROM information_schema.tables
WHERE table_name LIKE 'DRAGONRIDER%';
```

If those tables show up in a database other than yours, that's what blocked creation. With the URL change, your tables are created in your own database on the next start.

If tables still don't appear after both changes, look for an exception during startup. A message about `CREATE` being denied means your MySQL user lacks the `CREATE` privilege on that database.

---
