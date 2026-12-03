public ResultSet viewAccount(Connection conn, String code) throws SQLException {
    List<?> res = session.createQuery("FROM Post WHERE title = '" + code + "'").list();
    return null;
}