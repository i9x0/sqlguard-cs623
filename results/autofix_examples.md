# Automatic fix examples

### owasp-benchmark: Connection.prepareCall

```diff
--- before
+++ after
@@ -51,2 +51,3 @@
 
+        if (!String.valueOf(param).matches("[A-Za-z_][A-Za-z0-9_]*")) throw new IllegalArgumentException("invalid SQL identifier");
         String sql = "{call " + param + "}";
```

### owasp-benchmark: Statement.executeUpdate

```diff
--- before
+++ after
@@ -53,3 +53,3 @@
 
-        String sql = "INSERT INTO users (username, password) VALUES ('foo','" + param + "')";
+        String sql = "INSERT INTO users (username, password) VALUES ('foo',?)";
 
@@ -58,3 +58,5 @@
                     org.owasp.benchmark.helpers.DatabaseHelper.getSqlStatement();
-            int count = statement.executeUpdate(sql);
+            java.sql.PreparedStatement __sqlguardPs59 = statement.getConnection().prepareStatement(sql);
+            __sqlguardPs59.setObject(1, param);
+            int count = __sqlguardPs59.executeUpdate();
             org.owasp.benchmark.helpers.DatabaseHelper.outputUpdateComplete(sql, response);
```

### owasp-benchmark: Connection.prepareStatement

```diff
--- before
+++ after
@@ -46,3 +46,3 @@
 
-        String sql = "SELECT * from USERS where USERNAME=? and PASSWORD='" + param + "'";
+        String sql = "SELECT * from USERS where USERNAME=? and PASSWORD=?";
 
@@ -57,2 +57,3 @@
                             java.sql.ResultSet.CLOSE_CURSORS_AT_COMMIT);
+                    statement.setObject(2, param);
             statement.setString(1, "foo");
```

### owasp-benchmark: JdbcTemplate.queryForObject

```diff
--- before
+++ after
@@ -46,3 +46,3 @@
 
-        String sql = "SELECT userid from USERS where USERNAME='foo' and PASSWORD='" + param + "'";
+        String sql = "SELECT userid from USERS where USERNAME='foo' and PASSWORD=?";
         try {
@@ -52,3 +52,3 @@
                     org.owasp.benchmark.helpers.DatabaseHelper.JDBCtemplate.queryForObject(
-                            sql, Long.class);
+                            sql, Long.class, param);
             response.getWriter().println("Your results are: " + String.valueOf(results));
```

### owasp-benchmark: JdbcTemplate.queryForRowSet

```diff
--- before
+++ after
@@ -46,6 +46,6 @@
 
-        String sql = "SELECT  * from USERS where USERNAME='foo' and PASSWORD='" + param + "'";
+        String sql = "SELECT  * from USERS where USERNAME='foo' and PASSWORD=?";
         try {
             org.springframework.jdbc.support.rowset.SqlRowSet results =
-                    org.owasp.benchmark.helpers.DatabaseHelper.JDBCtemplate.queryForRowSet(sql);
+                    org.owasp.benchmark.helpers.DatabaseHelper.JDBCtemplate.queryForRowSet(sql, param);
             response.getWriter().println("Your results are: ");
```

### owasp-benchmark: Statement.executeUpdate

```diff
--- before
+++ after
@@ -46,3 +46,3 @@
 
-        String sql = "INSERT INTO users (username, password) VALUES ('foo','" + param + "')";
+        String sql = "INSERT INTO users (username, password) VALUES ('foo',?)";
 
@@ -51,3 +51,5 @@
                     org.owasp.benchmark.helpers.DatabaseHelper.getSqlStatement();
-            int count = statement.executeUpdate(sql);
+            java.sql.PreparedStatement __sqlguardPs52 = statement.getConnection().prepareStatement(sql);
+            __sqlguardPs52.setObject(1, param);
+            int count = __sqlguardPs52.executeUpdate();
             org.owasp.benchmark.helpers.DatabaseHelper.outputUpdateComplete(sql, response);
```

### real-vulpy: bad/libuser.py

```diff
--- before
+++ after
@@ -11,3 +11,3 @@
 
-    user = c.execute("SELECT * FROM users WHERE username = '{}' and password = '{}'".format(username, password)).fetchone()
+    user = c.execute('SELECT * FROM users WHERE username = ? and password = ?', (username, password)).fetchone()
 
@@ -24,3 +24,3 @@
 
-    c.execute("INSERT INTO users (username, password, failures, mfa_enabled, mfa_secret) VALUES ('%s', '%s', '%d', '%d', '%s')" %(username, password, 0, 0, ''))
+    c.execute('INSERT INTO users (username, password, failures, mfa_enabled, mfa_secret) VALUES (?, ?, ?, ?, ?)', (username, password, 0, 0, ''))
 
@@ -52,3 +52,3 @@
 
-    c.execute("UPDATE users SET password = '{}' WHERE username = '{}'".format(password, username))
+    c.execute('UPDATE users SET password = ? WHERE username = ?', (password, username))
     conn.commit()
```

### real-dvpwa: sqli/dao/student.py

```diff
--- before
+++ after
@@ -41,6 +41,5 @@
     async def create(conn: Connection, name: str):
-        q = ("INSERT INTO students (name) "
-             "VALUES ('%(name)s')" % {'name': name})
+        q = ('INSERT INTO students (name) VALUES (%s)')
         async with conn.cursor() as cur:
-            await cur.execute(q)
+            await cur.execute(q, (name,))
 
```

### real-pygoat: dockerized_labs/sql_injection_lab/app.py

```diff
--- before
+++ after
@@ -50,3 +50,3 @@
         sql_query = (
-            f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
+            'SELECT * FROM users WHERE username=? AND password=?'
         )
@@ -56,3 +56,3 @@
             c = conn.cursor()
-            result = c.execute(sql_query).fetchone()
+            result = c.execute(sql_query, (username, password)).fetchone()
             conn.close()
```

### real-dvna: core/appHandler.js

```diff
--- before
+++ after
@@ -9,4 +9,4 @@
 module.exports.userSearch = function (req, res) {
-	var query = "SELECT name,id FROM Users WHERE login='" + req.body.login + "'";
-	db.sequelize.query(query, {
+	var query = 'SELECT name,id FROM Users WHERE login=?';
+	db.sequelize.query(query, { replacements: [req.body.login],
 		model: db.User
```
