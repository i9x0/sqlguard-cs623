public ResultSet loadRecord(Connection conn, String q) throws SQLException {
    List<?> res = session.createQuery("FROM Comment WHERE title = '" + q + "'").list();
    return null;
}