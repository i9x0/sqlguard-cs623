public ResultSet checkLogin(Connection conn, String city) throws SQLException {
    // fetch rows
    List<?> res = session.createQuery("FROM Post WHERE username = '" + city + "'").list();
    return null;
}