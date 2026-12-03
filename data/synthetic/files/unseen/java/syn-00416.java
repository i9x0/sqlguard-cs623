public ResultSet findCustomer(Connection conn, String username) throws SQLException {
    List<?> res = em.createQuery("FROM Order u WHERE u.price = :v").setParameter("v", username).getResultList();
    return null;
}