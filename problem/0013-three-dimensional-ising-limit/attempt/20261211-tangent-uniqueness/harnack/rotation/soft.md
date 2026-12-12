# 弱能量尾与纯标量反测

采用[远环局域酉](cloud.md)、[轨道平均 (1)–(5)](orbit.md)、c4-05 [锐时应力 (3)](../../../20261211-ising-c4-05/boost/limit.md)、[势上盖 (1)](../../../20261211-ising-c4-05/boost/potential.md)和它们的候选输入。$A$ 为物理能量，$D$ 为同一真面上的相对梯度，$P=(A,\mathbf P)$，$b=(A+P_1)/\sqrt2$，$\Pi_\epsilon=\mathbf1_{[0,\epsilon]}(A)$。仍在固定实际切线上工作。

## 所检验的条件

本组构造一列实时间标量分布的真空向量族 $\zeta_n$，其质量支在固定正紧段，取
$$
                        z_n=\zeta_n[b^2 e^{-p_0}].
$$
此处 $b$ 同时表示联合谱上的相应线性函数。按[轨道平均末节](orbit.md)，每份载体只有静止系自旋零。对任一固定 $j$，$\|(1+A)^j z_n\|$ 有共同上盖，实推进和小角虚推进在此图中有共同连续模。又有
$$
  \boxed{\begin{aligned}
      &z_n\rightharpoonup0,\qquad \lim_n\|z_n\|>0,\\
      &\lim_{\epsilon\downarrow0}\limsup_n
                              \|\Pi_\epsilon C z_n\|=0
                        &&\text{对每份固定有界局域算子 }C,\\
      &\limsup_n \int_{|y|>L} |D_y z_n|^2d\mu\le C L^{-1/2}
                        &&(L\ge2).
    \end{aligned}}                                                  \tag{1}
$$
$C$ 可取有界菱形内的增广代数、其固定 Poincaré 变换与有限和积。第一行和能量结论由轨道稿的正指数版本及正紧质量带直接得到。若还希望 $e^A z_n$ 本身一致有界，可以用 $\zeta_n[e^{-c p_0}]$、$c>2$ 的版本。两个版本都适用以下证明。

因此仅凭这些**向量性质**，不能推出强预紧。这里没有构造在算子上同时满足[两楔条带三项](../../../20261211-ising-c4-07-radial-comparison/bending/strip.md#输入)的序列，尤其没有证明两份楔响应可在负能量图中互换。本页不作为那种更强假设的反例。

## 局部操作后的零能端

沿用[轨道稿](orbit.md)记 $a_g(p)=b(p)^2 e^{-p_0} f(g^{-1}p)$，$a(g,x)$ 是它的逆 Fourier 核。对任意固定 $S>0$，由 (1) 号对角极限并在有限实时间段积分，
$$
   \lim_n\|\operatorname{sinc}(SA/2) C z_n\|^2
       =c_*\int_{\mathcal H}\lim_j
          \|\operatorname{sinc}(SA/2) C a_g(P) U_g\psi_j\|^2\,d(gK).
                                                                    \tag{2}
$$
确实谱乘子的平方用三角形时间核。每个被积式的极限由远环递推在两种平移参数下的对角极限给出，可先截在紧参数上，再按[轨道稿 (4)](orbit.md)的绝对上盖移去。$\operatorname{sinc}(x)=\sin(x)/x$。

取[远环稿 (5)](cloud.md)的 $S=S_l\to\infty$。在 (2) 右侧的范数内，把 $a_g(P)$ 写成 $a(g,x)$ 对 $T(x)$ 的积分。对固定 $g,x$ 上极限趋零，按 $|a(g,x)|\,\|C\|$ 支配可先对 $x$ 积分，再在 $g$ 上取平方积分。由此 (2) 沿所取 $S_l$ 趋零。因 $\operatorname{sinc}(S_l E/2)$ 在 $0\le E\le S_l^{-1}$ 上有共同正下盖，谱投影单调性给 (1) 第二行。这里同时允许 $C$ 为未经时间磨光的有界局部操作。

## 势与锐时应力

取 $0\le\chi\le1$ 光滑径向窗，在单位圆盘为一，在半径二外为零，沿半径非增。写 $\chi_L(y)=\chi(y/L)$，$q_L=\chi_{2L}-\chi_L$。只需二幂 $L$。设 $\mathcal V=\operatorname{Dom}\sqrt{1+A}$。由[真空势 (1)](../../../20261211-ising-c4-05/boost/potential.md)对 $\chi_L$ 的 $L^1$ 二阶导数取固定上盖、$L^2$ 二阶导数取 $C/L$，时间参数取 $\sqrt L$，有
$$
  \begin{split}
      T_{00}(\chi_L,0)&=D^*\chi_L D-\mathcal U_{\chi_L},\qquad
        \|\mathcal U_{\chi_L}\|_{\mathcal V\to\mathcal V^*}
                                      \le C L^{-1/2}.
  \end{split}                                                        \tag{3}
$$
对 $q_L$ 相同。记 $\mathcal E_{>L}(u)=\int_{|y|>L}|D_yu|^2d\mu$。

先对未经积分的 $u=\psi_j(g,x)=T(x)U_g\psi_j$，有
$$
         \mathcal E_{>L}(\psi_j(g,x))
              \le C(1+|x|)^a e^{a d(g)}L^{-1/2}                    \tag{4}
$$
其中 $a$ 为某固定正数，对所有 $j$ 一致。$x$ 是三维实平移参数。为证，先看 $L\ge10(1+|x|)$。在 $T_{00}(q_L,0)$ 配对中，凡与该锐时环严格类空的变换后酉都可移到另一端抵消。该对易由[远环递推](cloud.md)所用的锐时极限给出。若 $R_k\le c L e^{-d(g)}$，该环变换后仍在小于 $L/2$ 的中心菱形内，故必能抵消。剩余酉的乘积作用于真空所得单位向量 $w$ 满足
$$
             \|A w\|\le C\sum_{R_k>c L e^{-d(g)}}
                          e^{d(g)}/R_k\le C'e^{2d(g)}/L ,
$$
用原环的平移导数上盖及半径几何增长。由 (3) 和 $0\le q_L\le1$，
$$
  |\langle u,T_{00}(q_L,0)u\rangle|
     =|\langle w,T_{00}(q_L,0)w\rangle|
                 \le C e^{2d(g)} L^{-1/2}.
$$
再由 (3) 对 $u$ 恢复标记能量，$\|A u\|\le C e^{d(g)}$。对 $L/2$ 以上的二幂环求和，$\sum_{k\ge0} q_{2^k L/2}=1-\chi_{L/2}$ 在半径 $L$ 外为一。这给 (4)，最小一档若不满足前述余量可先将 $10$ 改成 $20$。对 $L<20(1+|x|)$ 直接用总能量上盖，增大固定幂 $a$ 即可。特别证明只用小环之间的类空局域性，没有判定大环是否与应力锥相交。

由 Minkowski 和 (4)，
$$
     \mathcal E_{>L}(a_g(P)U_g\psi_j)
             \le C e^{a d(g)}L^{-1/2}
                     \left(\int |a(g,x)|(1+|x|)^{a/2}d^3x\right)^2 .
                                                                    \tag{5}
$$
右侧按双曲面积可积，由[轨道核 (4)](orbit.md)。

## 先取总能量和内截断之差

不能把 (5) 直接用于带 $\sqrt n$ 的整份轨道积分并再取三角不等式。取 $T_{00}(\chi_{L/2},0)$ 作为[对角极限 (1)](orbit.md)的局域型。总能量 $A$ 的同一对角极限也成立，只在一个 $a_g$ 上多乘 $p_0$，可按平移分部及图范数逼近。故
$$
  \begin{split}
   &\lim_n\langle z_n,(A-T_{00}(\chi_{L/2},0))z_n\rangle\\
      &\quad=c_*\int_{\mathcal H}\lim_j
       \langle a_g(P)U_g\psi_j,
            (A-T_{00}(\chi_{L/2},0))a_g(P)U_g\psi_j\rangle d(gK) .
  \end{split}                                                        \tag{6}
$$
右侧的绝对值由 (3) 和 (5) 上盖于 $C L^{-1/2}$，因为 $1-\chi_{L/2}$ 支在半径 $L/2$ 外，势项的图范数上盖乘 $\|a_g(P)U_g\psi_j\|_{\mathcal V}^2$ 的可积一致界。左侧对 $z_n$ 再用 (3)，得
$$
           \limsup_n\mathcal E_{>L}(z_n)
                       \le C L^{-1/2}
$$
因 $\mathcal V$ 范数有共同上盖。由二幂半径推广至任意 $L\ge2$。这完成 (1)。
