public ResultSet lookup(Connection conn, String pid) throws SQLException {
    List<?> res = session.createQuery("FROM Account WHERE price = '" + pid + "'").list();
    return null;
}