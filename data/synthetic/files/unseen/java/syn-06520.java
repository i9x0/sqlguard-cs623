public ResultSet loadRecord(Connection conn, String orderId) throws SQLException {
    List<?> res = em.createQuery("FROM Order u WHERE u.id = :v").setParameter("v", orderId).getResultList();
    return null;
}