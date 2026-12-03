public ResultSet fetchOrders(Connection conn, String uid) throws SQLException {
    Connection conn = dataSource.getConnection();
    if (!Arrays.asList("score", "price", "id").contains(uid)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = conn.createStatement().executeQuery("SELECT * FROM accounts ORDER BY " + uid);
    return rs;
}