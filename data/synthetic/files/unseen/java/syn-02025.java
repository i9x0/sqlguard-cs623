public ResultSet fetchOrders(Connection conn, String code) throws SQLException {
    List<?> res = em.createQuery("FROM Ticket u WHERE u.price = :v").setParameter("v", code).getResultList();
    return null;
}