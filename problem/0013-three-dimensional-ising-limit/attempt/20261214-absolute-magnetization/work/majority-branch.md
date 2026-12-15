# 反馈过线值在小水平的统一解析展开

沿用[逐站稳定性](majority-profile.md)和[正反馈过线隙](majority-feedback.md)的真实格点输入，$f$ 固定、$R$ 充分大。记 $c=a^2,\ a>0$，$r=\sqrt{u_\phi}$，$w_i=\sqrt{\rho_i}\phi_i$，$S(v)=\sum_i w_i v_i\sigma_i$。$S(\mathbf1)$ 是前稿的 $S_\phi$。归一到零场 Perron 值 $\lambda$，定义
$$
    \mathcal E=\left\langle 1-q,(I-P)^{-1}_{\nu^\perp}(1-q)\right\rangle_\nu,
       \qquad K_6=\frac{\kappa_6(S(\mathbf1))}{\lambda^3 r^3}.
$$
这里 $q$ 是[逐站稿 (6)](majority-profile.md#小水平的逐站首项)的四阶剖面，$P$ 在本页始终为 Perron 方向的 Markov 算子。$\mathcal E\ge0$，且
$\operatorname{Var}_\nu q\le \mathcal E\le g_f^{-1}\operatorname{Var}_\nu q$。

**结论。** 有不依赖半径或四阶缺口的复圆盘 $|a|<a_f$，其上 $(\Theta_{a^2}(\rho)/\lambda-1)/r$ 从正实支解析延拓且一致有界。对足够小的正 $a$，
$$
 \boxed{\quad
 \frac{\Theta_c(\rho)}\lambda
   =1-\sqrt{2/3}\,r a+
       r a^2\left(\frac{K_6}{15}+\frac{2r}{3}\mathcal E\right)
                 +O_f(r a^3).
 \quad}                                                           \tag{1}
$$
单独比较在零场最优方向上试探的结果，有更小的绝对余项
$$
   \boxed{\quad
 \frac{\Theta_c(\rho)-\mathcal N_c(S(\mathbf1))^2}{\lambda}
       =\frac23 u_\phi c\,\mathcal E+O_f(u_\phi c^{3/2}).
   \quad}                                                         \tag{2}
$$
这分开了同一射线上六阶响应的影响与改变最优方向带来的二阶收益。$r$ 很小时实际磁强可以很大，故不能直接在原始强度的小圆盘内作统一微扰。

## 以四阶量为单位的系数

对整数 $k\ge2$ 取齐次多项式
$$
    A_k(v)=\frac{\kappa_{2k}(S(v))}{(2k)!\lambda^k r^k},
 \qquad
    C_{i,k}(v)=
     \frac{\sqrt{\rho_i}\,\kappa_{2k}(\sigma_i,S(v),\ldots,S(v))}
             {\phi_i(2k-1)!\lambda^k r^k}.
$$
$C_{i,k}$ 有 $2k-1$ 个 $S(v)$ 槽。对 $\|v\|_\infty\le2$ 的任意复向量，
$$
       |A_k(v)|+\sup_i |C_{i,k}(v)|\le C_f^k .                      \tag{3}
$$

先看 $0\le v\le1$。令 $b_j$ 为 $E e^{tS(v)}$ 的正虚零点的倒平方，即配对因子为 $1+b_j t^2$。由[一维乘积](majority-feedback.md#一维读数的锐首项)，
$$
        \sum_j b_j^2=-\kappa_4(S(v))/12\le \lambda^2 r^2/12 .
$$
这里用负四点的逐项非负。取更高幂和就得 $A_k$ 的界。对指定的格站，用[单腿表示 (3)](majority-stability.md#真实场上的逐站余量)，其正测度只支在零和上述 $b_j$ 上。测度的一阶矩为 $-\kappa_4(\sigma_i,S(v),S(v),S(v))/6$。由[逐站亏损上盖 (3)](majority-profile.md#带一枚固定格点的四阶量)，乘 $\sqrt{\rho_i}/\phi_i$ 后至多 $C_f\lambda^2 r^2$。再乘 $\max_j b_j^{k-2}$ 得 $C_{i,k}$ 的界。$v=0$ 显然成立。

延拓到复向量不需要对每个高阶混合系数有符号输入。若 $m$ 次齐次多项式在 $[0,1]^n$ 内模至多 $D$，用子集和的极化公式，在同一盒内任意 $m$ 个槽的多线性型模至多 $D\,2^m m^m/m!$。写实部和虚部各为正负部之差，展开后每槽至多多付八倍，故 (3) 对复二倍盒成立。稍小盒内各个固定阶的方向导数按上确界范数也一致有界到指数因子，由 Cauchy 公式得到，不付站点数。

## 解出均值和方向

写 $h_i=t w_i v_i$，规定 $E_\nu v=1$，其中 $\nu_i=\phi_i^2$。令 $y=t^2\lambda r$。设
$$
 \begin{aligned}
    F_i(v,y)&=\sum_{k\ge2} C_{i,k}(v)y^{k-1},\\
    D(v,y)&=\sum_{k\ge2}(1-k)A_k(v)y^{k-2}.
 \end{aligned}
$$
按 (3)，这些函数在 $\|v-\mathbf1\|_\infty<1/2$、$|y|<b_f$ 一致解析有界。对应的真实正源级数在此小区间确实收敛到磁化与压力，因 $t^2\max b_j$ 一致小于一。直接对照[正解及过线条件](feedback.md)，方程等价于
$$
   \frac{\theta}{\lambda}v=Pv+rF(v,y),\qquad
                      a^2=y^2 D(v,y) .                              \tag{4}
$$
第一式取均值得 $\theta/\lambda=1+rE_\nu F$。在 $\nu$ 均值一的仿射平面解
$$
    v-\mathbf1=r(I-P)^{-1}_{\nu^\perp}
                      [F(v,y)-v E_\nu F(v,y)] .                      \tag{5}
$$
$P_{ij}\ge c_f\nu_j$ 给均值零空间上逆阵的上确界范数一致有界，见[逐站稿 (5)](majority-profile.md#两个方向和逆阵)。$F$ 和它的 $v$ 导数都是 $O_f(|y|)$，$r\le\sqrt2$。所以 (5) 在充分小的统一圆盘上是严格收缩，给解析的 $v(y)$，且 $\|v-\mathbf1\|_\infty=O_f(r|y|)$。$D(\mathbf1,0)=1/24$，故 $a=y\sqrt{D(v(y),y)}$ 在统一圆盘内有 $y=\sqrt{24}\,a+O_f(a^2)$ 的解析逆，这也可对 $y=a/\sqrt D$ 用收缩。正实小参数给正 $v,y,t$，由实解唯一，所得分支就是所需的过线值。

同样允许给质量表作复修改 $\rho_i\mapsto\rho_i e^{\tau_i}$，规定 $\|\tau\|_\infty<b'_f$。保持 $w,\nu,\lambda,r$ 为原表参数，(4) 第一式右边逐站多乘 $e^{\tau_i}$，第二式不变。在 (5) 将 $rF$ 整体换为
$(D_{\exp\tau}-I)Pv+rD_{\exp\tau}F$ 即可。$y=0$ 时所解出的 $\theta$ 正是新表的线性 Perron 值在此邻域的解析延拓。这给出额外结论，在较小圆盘上有
$$
 \left|\log\frac{\Theta_{a^2}(e^\tau\rho)}
                 {\lambda_{\max}(D_{\sqrt{e^\tau\rho}}G
                                   D_{\sqrt{e^\tau\rho}})}\right|
                 \le C_f r |a|,                                    \tag{6}
$$
分母在复参数处取上述解析支。因收缩解相对 $y=0$ 的变化为 $O_f(r|y|)$，所以界也含 $r$。故任意固定阶的对数质量混合导数，方向各自上确界至多一时，都有 $O_{f,k}(\sqrt{c\,u_\phi})$ 的比较界。

## 首两阶与方向代价

以下取原质量表。由 $C_{i,2}(\mathbf1)=-q_i/6$ 和 (5) 得
$$
       v(y)=\mathbf1+\tfrac16 r y\,\Psi+O_f(r y^2),\qquad
                     \Psi=(I-P)^{-1}_{\nu^\perp}(1-q).
$$
$E_\nu(q\Psi)=-\mathcal E$，因而
$$
 \begin{aligned}
 E_\nu F(v(y),y)
      &= -y/6+y^2\left(r\mathcal E/12+K_6/120\right)+O_f(y^3),\\
 D(v(y),y)
      &=\tfrac1{24}\left[1-y(2r\mathcal E/3+K_6/15)\right]
                                                       +O_f(y^2).
 \end{aligned}                                                     \tag{7}
$$
第一行的一阶方向改变有三份 $S(v)$，第二行有四份，所以分别乘三和四。由第二行反解
$$
           y=\sqrt{24}\,a+24a^2(r\mathcal E/3+K_6/30)+O_f(a^3).
$$
代入第一行得 (1)。在单独射线上 $v=\mathbf1$，过线条件只解 $a=y_0\sqrt{D(\mathbf1,y_0)}$，[一维最优性](feedback.md#两个互为对偶的磁化单位)给 $\mathcal N_c(S(\mathbf1))^2/\lambda=1+rE_\nu F(\mathbf1,y_0)$。它的二阶展开正是删去 (1) 中 $\mathcal E$ 项。两支的 $y$ 之差为 $O_f(r |a|^2)$，由 $D(v(y),y)-D(\mathbf1,y)=O_f(r|y|)$ 得到。故在整个小复圆盘上，两个单位之差除以 $\lambda$ 是 $O_f(r^2 |a|^2)$。再作一次 Cauchy 余项估计得到 (2)。

(2) 的非负首项可识别四阶亏损沿零场 Perron 方向是否驻定，见[逐站稿 (6)](majority-profile.md#小水平的逐站首项)。该驻定性与不同半径处过线值的比是否收敛仍是不同条件。
