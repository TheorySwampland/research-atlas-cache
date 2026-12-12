# 同号系数的两侧界与取等测试

Lacia，ising-02。采用[剪切位置核 (1)](profile.md)的模型和候选输入。保持其符号，令 $c_*=729/16$。$A_h=\int h^2a\,dm$，$C_h=\int h^2 f\,dm$，其中 $f(X)=F_X(1,1,1)$。下文没有对已扣除的核直接取正性。

## 结论

平衡窗上有
$$
 \boxed{\quad
      \liminf_h\left(A_h-c_* |C_h|\right)>-\infty .
 \quad}                                                            \tag{1}
$$
因此若 $m(S)=\infty$，则 $\limsup_h|C_h|/A_h\le16/729$。在任何固定切线 $X$ 上还有
$$
                  |f(X)|\le (16/729)a(X).                           \tag{2}
$$
此条只需单切线的上游，证明在末节。常数对这份剪切位置核的正性是锐的，未主张存在达到边界的实际模型。

更精确地，对 $\sigma=\pm1$ 取
$$
               m_\sigma=\liminf_h(A_h-\sigma c_* C_h).
$$
若 $m_\sigma<\infty$，则有下面的有限二次型不等式 (6)。即使两项各自发散，也只需这份组合沿某个子列有上界。未证明实际有这样的子列。

## 主项作为位置核

取 $p,q>0$，两行依次为 $v_p/p$ 和 $v_{-p}/p$。令
$$
    \rho_\lambda(v)=\frac{2\lambda^3}{\pi(\lambda^2+v^2)^2},\qquad
           \omega_\lambda(v)=\left(\frac{\lambda-i v}{\lambda+i v}\right)^4.
$$
$\rho_\lambda$ 是概率密度，$|\omega_\lambda|=1$。对任意实 $A,C$，把[位置核稿](profile.md)的主项取成 $A K_0+C K_1$，则
$$
  \boxed{\quad
    \left(\frac{A K_0(\epsilon p,\eta q;y)
                       +C K_1(\epsilon p,\eta q;y)}{pq}\right)_{\epsilon,\eta}
         =
     4\int_0^\infty\!\!\int_{\mathbb R}
       e^{-(p+q)\lambda} e^{iyv}\rho_\lambda(v)
       \begin{pmatrix}
           A&-c_* C\omega_\lambda(v)\\
           -c_* C\overline{\omega_\lambda(v)}&A
       \end{pmatrix}
                         dv\,d\lambda .
   \quad}                                                          \tag{3}
$$
这里两行均按先正后负排列，内积第二槽线性，左边的 $K_0,K_1$ 含 $|pq|$。整体因子 $4$ 对应 $\int \rho_\lambda dv=1$ 及 $K_0(p,q;0)=4pq/(p+q)$。

确实 $\int e^{iyv}\rho_\lambda(v)dv=(1+\lambda|y|)e^{-\lambda|y|}$，再对长度积分得对角式。非对角项在 $u=v/\lambda$ 变量为
$$
  \rho_\lambda(v)\omega_\lambda(v)dv
     =\frac2\pi\left(\frac1{(1+iu)^4}
             -\frac4{(1+iu)^5}+\frac4{(1+iu)^6}\right)du.
$$
把 $(1+iu)^{-n}$ 写为 $\int_0^\infty t^{n-1}e^{-t-iut}dt/(n-1)!$，见其 Fourier 变换在 $y\le0$ 消失，$y>0$ 时上式的变换为
$$
           4 e^{-z}z^3(1/6-z/6+z^2/30),\qquad z=\lambda y .
$$
乘 $e^{-(p+q)\lambda}$ 后的长度积分为 $4 y^3(d-y)^2/(d+y)^6$，$d=p+q$。系数 $-4c_* C$ 给 $-729 C$。下行由共轭及反号得到。

## 消去一条特征方向

取有限和
$$
       G(\lambda,v)=\sum_j e^{-p_j\lambda}\chi_j(v),
      \qquad p_j>0,\qquad \widehat\chi_j\in C_c^\infty(\mathbb R).
$$
两行测试函数为
$$
    G_+(\lambda,v)=(\lambda-i v)^4G(\lambda,v),\qquad
    G_-(\lambda,v)=\sigma(\lambda+i v)^4G(\lambda,v).
$$
于是 $\omega_\lambda G_-=\sigma G_+$。按 (3)，这两行的二次型值恰为
$$
           (A-\sigma c_* C)\mathfrak a(G),\qquad
    \mathfrak a(G)=8\int_0^\infty\!\!\int_{\mathbb R}
       \rho_\lambda(v)(\lambda^2+v^2)^4|G(\lambda,v)|^2dv\,d\lambda .
                                                                    \tag{4}
$$
$\mathfrak a$ 在非零 $G$ 上有限且严格正。长度大端由指数，位置大端由 Schwartz 尾，零端用 $\rho_\lambda(v)(\lambda^2+v^2)^4=2\lambda^3(\lambda^2+v^2)^2/\pi$。

把两行写成 $\sum_{j,k}\lambda^k e^{-p_j\lambda} g_{\epsilon,j,k}(v)$，$0\le k\le4$。位置侧各系数的 Fourier 变换仍光滑紧支。对[位置核稿 (1)](profile.md)的余项 $D$，置
$$
 \begin{aligned}
       \mathfrak d_\sigma(G)
        =\sum_{\epsilon,\eta,j,l,k,n}
           \int_{\mathbb R}
            &\frac{\widehat{\overline{g_{\epsilon,j,k}}g_{\eta,l,n}}(y)}
                  {2\pi}\\
          {}\cdot&
         \left.(-\partial_p)^k(-\partial_q)^n
          \frac{D(\epsilon p,\eta q;y)}{pq}\right|_{p=p_j,q=p_l}dy .
 \end{aligned}                                                       \tag{5}
$$
约定 $\widehat g(y)=\int e^{-iyv}g(v)dv$。在物理空间取同样的两行线性组合，把 $\lambda^k e^{-p_j\lambda}$ 替换为 $(-\partial_p)^k(v_{\epsilon p}/p)|_{p=p_j}$，位置函数由 $\mu_X$ 配对。具体是
$$
  \int h^2\sum_{\epsilon,\eta,j,l,k,n}
      \left\langle a_{\epsilon,j,k},
        \mu_X(\overline{g_{\epsilon,j,k}}g_{\eta,l,n})
                       a_{\eta,l,n}\right\rangle_X dm,\qquad
   a_{\epsilon,j,k}=\left.(-\partial_p)^k(v_{\epsilon p}/p)\right|_{p=p_j}.
$$
此式非负。确实允许先将位置函数用简单函数逼近，逐个不交位置片上只取正算子的二次型。对每个有限中心窗这些波的质量范数均有统一上盖。用 Fourier 反演和[位置核稿 (1)](profile.md)得
$$
          0\le (A_h-\sigma c_* C_h)\mathfrak a(G)
                                +\mathfrak d_\sigma(G)+o(1).
$$
只需固定 $G$，不在 $G$ 的单位球上主张误差一致。取一个非零 $G$，两种符号均用，即得 (1)。由于 $a$ 在所有切线上有统一正下界，$m(S)=\infty$ 时 $A_h\to\infty$，故得所称比值界。在 $m_\sigma<\infty$ 时，余下的有限不等式为
$$
       \boxed{\qquad
              \mathfrak d_\sigma(G)+m_\sigma\mathfrak a(G)\ge0
                        \quad\text{对所有上述 }G.
        \qquad}                                                     \tag{6}
$$
给定主项 $A,C$ 时，$A\ge c_*|C|$ 使 (3) 中矩阵逐点正半定，反向由 (4) 的两份测试给出。这说明常数在所述正性问题中不能改进。

## 固定点

设 $X$ 为尺度流的固定点。按[单纤维零值](../balance/fiber.md)，$Z$ 在正长度上为零。$D_X$ 是 $(4a(X)/\pi)dM$，因所有正缩放保持该阶的质量测度，常数由 $a$ 的定义决定。按 08 [右逆 (1)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md)的标量方程证明，此时没有 $Z$ 和 $N$ 的输入，所以 $v_{\pm p}/p$ 只有指数波。具体在此单条不变概率的正长度表示中 $D(D-1)v_1-\lambda^2v_1=0$，平方可积只留 $e^{-\lambda}$ 项，横反射给另一条。这里仅用右逆稿 (3) 的方程、单切线伸缩和 $v$ 的底空间范数。无须在此归一 $\int b=1$。

因此[三动量稿 (3)](triple.md#固定两个绝对值之和)的差恒零，纯剪切有理差亦为零。按该稿的共振消元和同号两步分拆，所有非零动量直接得到
$$
     Q_X=a(X)Q^0+f(X)y^2(x+z-y)^2L .
$$
于是 $\mathcal M_X=a(X)K_0+f(X)K_1$，没有 $D$ 项。在 $y=0$ 按有理质量内积成立，所有 $p,q$ 的非零段导数由等式本身给出。单切线使用 (4) 的两份非负测试即得 (2)。

**范围。** 一般情形 (6) 的前提不由 (1) 推出。若 $m_+=m_-=\infty$，两行测试的主项都可能淹没有限部分。即使有 (6)，本页也未推出迹常数 $B$ 消失。
