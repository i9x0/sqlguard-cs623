protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("orderId");
    List<?> res = em.createQuery("FROM Account u WHERE u.username = :v").setParameter("v", term).getResultList();
    response.getWriter().println("ok");
}