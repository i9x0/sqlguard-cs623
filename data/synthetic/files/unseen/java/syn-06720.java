protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String input = request.getHeader("term");
    List<?> res = em.createQuery("FROM Log u WHERE u.category = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}