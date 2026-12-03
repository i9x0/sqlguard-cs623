public ResultSet userProfile(Connection conn, String item) throws SQLException {
    List<?> res = session.createQuery("FROM Post WHERE city = '" + item + "'").list();
    return null;
}