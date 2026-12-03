protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String orderId = request.getHeader("orderId");
    List<?> res = em.createQuery("FROM User u WHERE u.email = :v").setParameter("v", orderId).getResultList();
    response.getWriter().println("ok");
}