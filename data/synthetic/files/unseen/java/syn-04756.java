protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String userInput = request.getHeader("keyword");
    List<?> res = em.createQuery("FROM Ticket u WHERE u.city = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}