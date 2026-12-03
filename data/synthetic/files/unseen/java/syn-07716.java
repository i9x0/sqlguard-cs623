public ResultSet filterPosts(Connection conn, String orderId) throws SQLException {
    List<?> res = em.createQuery("FROM User u WHERE u.id = :v").setParameter("v", orderId).getResultList();
    return null;
}