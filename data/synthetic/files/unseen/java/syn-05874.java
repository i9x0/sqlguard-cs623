public ResultSet report(Connection conn, String q) throws SQLException {
    List<?> res = session.createQuery("FROM Product WHERE dept = '" + q + "'").list();
    return null;
}