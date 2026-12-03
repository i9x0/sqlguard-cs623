public ResultSet userProfile(Connection conn, String category) throws SQLException {
    List<?> res = session.createQuery("FROM User WHERE category = '" + category + "'").list();
    return null;
}