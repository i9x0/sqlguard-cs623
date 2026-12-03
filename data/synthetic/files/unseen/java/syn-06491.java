public ResultSet lookup(Connection conn, String uid) throws SQLException {
    List<?> res = session.createQuery("FROM Payment WHERE email = '" + uid + "'").list();
    return null;
}