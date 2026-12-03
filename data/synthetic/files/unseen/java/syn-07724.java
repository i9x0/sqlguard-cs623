protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("item")[0];
    List<?> res = em.createQuery("FROM Order u WHERE u.price = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}