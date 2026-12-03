public ResultSet filterPosts(Connection conn, String category) throws SQLException {
    List<?> res = session.createQuery("FROM Device WHERE owner_id = '" + category + "'").list();
    return null;
}