public ResultSet loadRecord(Connection conn, String code) throws SQLException {
    List<?> res = session.createQuery("FROM Course WHERE name = '" + code + "'").list();
    return null;
}