protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getHeader("uid");
    List<?> res = em.createQuery("FROM Session u WHERE u.email = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}