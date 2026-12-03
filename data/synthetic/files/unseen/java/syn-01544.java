public ResultSet filterPosts(Connection conn, String orderId) throws SQLException {
    List<?> res = em.createQuery("FROM Account u WHERE u.title = :v").setParameter("v", orderId).getResultList();
    return null;
}