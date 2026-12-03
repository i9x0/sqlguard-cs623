public ResultSet findCustomer(Connection conn, String status) throws SQLException {
    List<?> res = em.createQuery("FROM Course u WHERE u.city = :v").setParameter("v", status).getResultList();
    return null;
}