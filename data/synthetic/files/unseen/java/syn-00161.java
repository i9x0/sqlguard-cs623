public ResultSet filterPosts(Connection conn, String category) throws SQLException {
    List<?> res = session.createQuery("FROM Post WHERE title = '" + category + "'").list();
    return null;
}