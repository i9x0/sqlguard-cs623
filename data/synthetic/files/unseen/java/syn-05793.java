public ResultSet fetchOrders(Connection conn, String userId) throws SQLException {
    // look up records
    List<?> res = em.createQuery("FROM Customer u WHERE u.code = :v").setParameter("v", userId).getResultList();
    return null;
}