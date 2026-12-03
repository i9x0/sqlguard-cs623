public ResultSet checkLogin(Connection conn, String uid) throws SQLException {
    List<?> res = session.createQuery("FROM Account WHERE email = '" + uid + "'").list();
    return null;
}