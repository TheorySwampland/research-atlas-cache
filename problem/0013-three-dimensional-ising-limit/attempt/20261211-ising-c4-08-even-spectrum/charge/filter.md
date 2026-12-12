# 两簇压力的外部光向动量滤波

Lacia，ising-c2-08。采用[同楔乘积 (1)–(8)](product.md)、[逆长度 (1)](../cluster/rate.md)、[光面迹图 (7)](flux.md)、[双簇真长度 (1)](../cluster/limit.md)及候选上游。固定一枚实际切线。用真实模差 $Q=b(Y^2+\Lambda^2)$，$G=bY$，$Y=i\partial_k$，$V_R=e^{-iRk}$，$H=\mathsf M^2=2ab-k^2$。外部测度为 $db\,dk/b$。在奇扇区无须假设 $\Lambda^2$ 是任何有界剖面测度的二阶矩。

## 结论

令
$$
   x_R=X_1\tau_R(X_2)\Omega,\qquad
   c_R=Z_1\tau_R(Z_2)\Omega,\qquad
   x_j=X_j\Omega,\quad c_j=Z_j\Omega .
$$
取[同楔乘积稿](product.md#任意两端的加法)的测试。每一槽都用一个楔内的两枚算子，允许两个槽同楔及 $c_R=x_R$。第二槽的 $X_2$ 有推进高斯卷积，第一槽 $Z_2$ 可有或没有。允许各固定阶平移微分及有限和。设 $E_b$ 为 $b$ 的谱投影，定义有限复测度
$$
  n_j(I)=\langle c_j,E_b(I)x_j\rangle,\qquad
  p_j(I)=\mathcal P(c_j,E_b(I)x_j),\qquad
  d\gamma=dp_1\,dn_2+dn_1\,dp_2 .
$$
$b$ 约化压力图 $\mathcal G$，所以 $p_j$ 确为有限复测度。具体用 $\mathcal G$ 上压力的有界图表示及谱定理，得 $\|p_j\|_{\rm TV}\le c\|c_j\|_{\mathcal G}\|x_j\|_{\mathcal G}$。

对外部窗 $h(b,g)$，令 $h_R=h(b,G/R)$，两个算子强对易。若 $h,l$ 光滑紧支于 $(0,\infty)\times\mathbb R$，则
$$
 \boxed{\begin{aligned}
  \lim_R\mathcal P(h_R c_R,l_R x_R)
       &=\int \overline{h(s_1+s_2,s_2)}\,l(s_1+s_2,s_2)
                                       \,d\gamma(s_1,s_2),\\
  \lim_R\mathcal J(h_R c_R,l_R x_R)
       &=8\int (s_1+s_2)\overline{h(s_1+s_2,s_2)}\,l(s_1+s_2,s_2)
                                       \,d\gamma(s_1,s_2).
 \end{aligned}}                                                     \tag{1}
$$
$\mathcal J$ 为[两端图式](../cluster/graph.md)的内部压力，保留外变量作重数。第一式也允许仅一端滤波，即一端取恒一。第二式在两端支在正紧 $b$ 带时还适用于下述矩形指示乘光滑窗，
$$
   h(b,g)=\mathbf1_{I_1}(b-g)\mathbf1_{I_2}(g),
                   \qquad I_1,I_2\Subset(0,\infty)
                   \quad\text{为任意正长度区间}.                   \tag{2}
$$
区间可任意窄。第一式对锐窗可按正紧 $b$ 带的 $\mathcal J/(8b)$ 读，未要求指示乘子保持 $\mathcal G$ 中外变量的微分域。有限个乘积之和用每一交叉项各自的 $n_j,p_j$ 后相加。各处紧中心积分可用共同的测试上盖，本文不要求跨切线取同一真空向量。

## 先在第一槽作 Fourier 测试

置 $U_R(s,t)=\exp(i s b+i tG/R)$。由 $V_R^* G V_R=G+Rb$，
$$
         U_R(s,t)c_R=
            \big(U_R(s,t) Z_1 U_R(s,t)^*\big)
                      V_R e^{itb} U_R(s,t)c_2.
$$
对每个固定 $s,t$，
$$
  \big\|U_R(s,t)c_R-
       (e^{isb}Z_1 e^{-isb}) V_R e^{i(s+t)b}c_2
                           \big\|_{\mathcal H_2(a)}\longrightarrow0 ,
       \qquad \mathcal H_j(a)=\operatorname{Dom}(1+a)^j .            \tag{3}
$$
第一簇的共轭连同二阶以内的 $a$ 平移导数在算子范数收敛，由紧支 Poincaré 磨光及平移生成元的线性变换。第二簇向量的相应图收敛由群强连续及零旋转把 $a$ 共轭为 $a,k,b$ 的固定二次参数组合。$V_R$ 与各平移对易。更明确地，对 $R\ge1$，
$$
        \|U_R(s,t)c_R\|_{\mathcal H_2(a)}
                        \le C(1+|t|)^4
$$
由 $e^{-ivG}a e^{ivG}=a-vk+v^2 b/2$ 和 $c_R$ 的平移图一致界。对推进高斯的各项，有限阶导数只多付推进参数的固定指数。

由[同楔乘积 (3)](product.md)的 $\mathcal H_{-2}(a)$ 一致界，可用 (3) 的后一个向量代替第一槽。对[该稿 (8)](product.md#任意两端的加法)的聚类，第一槽的两个紧局域测试可分别沿 $v$ 作任意固定平移。实际证明只在大 $R$ 交换两簇中的紧局域算子，要求有界对楔代表的是第二槽 $X_2$。对移后的第二簇如有高斯，先在普通向量中截去参数尾。这就给出
$$
      \lim_R \mathcal P(U_R(s,t)c_R,x_R)=
                  \int e^{-i(s(s_1+s_2)+t s_2)}\,d\gamma(s_1,s_2).
                                                                    \tag{4}
$$
固定紧平移的 $p_j$ 也可直接按 $b$ 与 $a,Q$ 强对易读出。式 (4) 的第一槽按 $\mathcal H_2(a)$ 读，对这些测试与图公式相同。因 $U_R$ 与 $Q$ 对易，平移多项式作用于 $c_R$ 都有 $Q$ 图，故每个固定 $R$ 时也可在 $\mathcal G$ 内求相应的 Fourier 积分。用上面多项式界及压力反对偶的一致上盖，对 $h$ 的 Fourier 表示作支配收敛，得
$$
            \lim_R\mathcal P(h_R c_R,x_R)
                  =\int\overline{h(s_1+s_2,s_2)}\,d\gamma .
                                                                    \tag{5}
$$

## 正紧 $b$ 带的外变量

固定 $K=[b_-,b_+]\Subset(0,\infty)$，令 $E=E_b(K)$。对 $x=x_R$，$x$ 及其平移多项式均在 $Q$ 域。由 $b\Lambda^2\le Q$ 的共同谱，$\Lambda^2 H^j E x$ 是底空间向量。置
$$
       v_{x,K}=(1+H)^{-2}\frac1{8b}
         \big( H^2\Lambda^2 E x-2H\Lambda^2 H E x+
                          \Lambda^2 H^2 E x+8H E x\big) .
$$
各个左侧 $H$ 幂均与 $(1+H)^{-2}$ 合用，未假设 $\Lambda^2$ 保持 $\operatorname{Dom}H$。则
$$
       \mathcal P(E c,x)=\langle (1+H)^2 E c,v_{x,K}\rangle
                                                                    \tag{6}
$$
对同类 $c$ 成立。确实在[光面迹 (7)](flux.md#压力的图延拓)中把 $Q$ 全移到第二槽，按 $b$ 带截断并在 $k$ 上分部。$[k^2,[k^2,Y^2]]=-8k^2$ 消去外动量项，得到 (6)。该计算也把 $E\mathcal P x$ 作为 $\mathcal H_{-2}(a)$ 分布辨认为 $(1+H)^2v_{x,K}$。例如先取外变量正紧带、$k$ 光滑紧支和内部质量有界的第一槽测试，对三个 $Q$ 作用在第二槽的项作分部，第一槽不必有 $\Lambda$ 域。再在外部的 $b,k$ 有界带上以质量谱及平移图稠密延拓即可。

要点是
$$
                    \boxed{\quad\sup_{R\ge1}\|v_{x_R,K}\|<\infty.\quad}  \tag{7}
$$
虽然逐项估计可能按 $R^2$ 增长，(6) 的内部式与 $k$ 对易，故 $v_{(1+k^2)^2x,K}=(1+k^2)^2 v_{x,K}$。两侧可先以任意有界 $k$ 带测试，闭性给全式。在 $K$ 上
$$
              (1+a)^2\le C_K(1+H)^2(1+k^2)^2 .
$$
于是
$$
        \|v_{x_R,K}\|\le C_K
             \|\mathcal P((1+k^2)^2 x_R)\|_{\mathcal H_{-2}(a)} .
$$
右侧由[同楔乘积 (3)](product.md)一致有界，因所有平移多项式保持测试种类。得 (7)。

对光滑窗，$h_R$ 保持所用的平移和 $Q$ 图，直接用零旋转的 Fourier 积分即可。它与 $b,H,\Lambda$ 强对易，故 (6) 把两端滤波等价于第一槽取 $(h\overline l)_R$。内部 $\mathcal J$ 的表达则取 $(8b h\overline l)_R$。代入 (5) 得 (1)。对仅有界的紧带外窗，$\mathcal J$ 的原图仍合法，因 $h_R$ 与每个内部算子对易。右端用 (6) 的外部配对即可。

## 锐窗的误差

以 $q(b,g)$ 表实际移到第一槽的窗，支在 $b\in K$。由 (7)，从 $q$ 换成光滑 $q_\delta$ 的压力误差受
$$
              C_K\|(q-q_\delta)_R(1+H)^2 E c_R\|
$$
控制。可将 $K$ 固定得略大，去掉 $E$ 而不改变差。取 $q_\delta$ 与 $q$ 一致有界，差只在矩形边界宽度 $O(\delta)$ 的邻域非零。$c_R$ 的 $(1+H)^2$ 导数是有限个两簇乘积之和。对其中每一项 $B_1\tau_R(B_2)\Omega$，联合谱 $(b,G/R)$ 的有限测度弱趋 $(s_1+s_2,s_2)$，按两单簇的普通 $b$ 谱平方测度相乘。直接用 (3) 的底空间收敛与普通聚类即可证明特征函数收敛，参见[双簇稿 (4)](../cluster/limit.md#仿射参数与中心)。无需两簇各自居中。各限制边界对应 $s_j$ 的正单点，因推进缩放使正 $b$ 谱绝对连续，见[双簇压力稿 (13) 前](cluster.md#含总光向动量的消项)，极限测度在该边界为零。故先取 $R$ 上极限再 $\delta\downarrow0$，上述误差趋零。$\gamma$ 同样不见任何正单点边界，因为相应的谱投影为零。得锐窗版本。

## 以任意小的光向动量盒读出单磁压力

固定一枚[单磁波](../cluster/magnet.md)中的正则化内部波 $z$，假设 $p_\star=\mathcal J_X(z,z)>0$。取 $f_1,f_2$ 为外部单位光滑波，分别支于 $b\in I_1^\circ,I_2^\circ$ 及有界横动量，置
$$
          u_j=f_j\otimes z,\qquad
          d\beta_j(s)=\left(\int|f_j(s,k)|^2 dk\right)\frac{ds}{s}.
$$
这里 $\beta_j$ 是概率。两波在奇扇区，属于 $\mathcal G$。两槽相同时，普通内积和压力的单簇谱测度为
$$
             dn_j=\|z\|^2d\beta_j,\qquad
             dp_j=\frac{p_\star}{8s_j}\,d\beta_j(s_j) ,
$$
取实光滑 $h$ 支于 $(b-g,g)\in I_1^\circ\times I_2^\circ$，在这两份 $b$ 支撑的乘积上为一。对于这些理想单簇向量，(1) 第二行的右侧等于
$$
  \boxed{\quad
       p_\star\|z\|^2\iint (s_1+s_2)(s_1^{-1}+s_2^{-1})
                      \,d\beta_1(s_1)d\beta_2(s_2)
                             \ \ge\ 4p_\star\|z\|^2>0 .
       \quad}                                                       \tag{8}
$$

这里不直接把两枚理想向量相乘。先用右楔奇的有界紧局域光滑测试在 $\mathcal G$ 中逼近 $u_j$，由[光面迹稿的图稠密](flux.md#压力的图延拓)及翻号投影。若另要求每簇有任意固定次数的 $\partial_b$，用[单侧稿末段](side.md#从总光向导数取回单簇)的向内平移逼近。第二簇最后作一次足够窄但固定的推进高斯卷积，仿射群给同一图收敛。对任意这类单簇图逼近，$n_j,p_j$ 都按全变差收敛，由首节的图估计。窗已固定在正紧 $b$ 带，所以 (1) 第二行右端趋于 (8)。取逼近足够好后再让 $R\to\infty$，得到真正偶的两簇乘积在给定小盒上的严格正压力下极限。若[磁波的正则化极限](../cluster/magnet.md)严格正，先固定一枚足够小的正则化参数即可。没有使用奇扇区的内部位置测度。

## 逐级缩盒至同一对质量比例

下面的精化不要求 (1) 的收敛有速率。设仍有上述一枚固定的磁波 $z$ 使 $p_\star>0$。固定任意开矩形 $D\Subset(0,\infty)^2$，其坐标为 $(b-g,g)$。固定整数 $m\ge2$，写
$$
             N(w)^2=\sum_{j=0}^m\|H^j w\|^2 .
$$
令 $T_{\ell,R}$ 为一列允许随 $R$ 变的算子，假定它们与全部外部窗 $h_R$ 强对易，且在每一份所取的**固定**两簇测试上有
$$
                 \sup_{R\gg1}\|T_{\ell,R}x_R\|<\infty
                                      \qquad(\ell=1,2,\ldots).
                                                                    \tag{9}
$$
可以只考虑有限项。这个条件专为带位置读数的图设计，例如若已证明定位矩对固定测试的统一上盖，可取位置算子相应幂作用在 $H^j$ 之后。这里与有界外部窗的强对易指保持域并可交换，不要求各 $T_{\ell,R}$ 相互对易。

给定任意正函数 $\delta(R)\to0$ 和 $d(R)\to\infty$，存在 $s^*=(s_1^*,s_2^*)\in D$、$R_n\to\infty$ 及偶波 $w_n$，满足
$$
 \boxed{\begin{aligned}
     &N(w_n)=1,\qquad \mathcal J(w_n,w_n)\ge c_D>0,\qquad
                  \sum_{\ell\le n}\|T_{\ell,R_n}w_n\|^2\le d(R_n)^2 ,\\
     &\left|b-G/R_n-s_1^*\right|\le\delta(R_n),\qquad
          \left|G/R_n-s_2^*\right|\le\delta(R_n)
                        \quad\text{于 }w_n\text{ 的共同谱支撑}.
 \end{aligned}}                                                    \tag{10}
$$
每个 $w_n$ 是一枚真正两簇向量经外部锐盒投影后乘常数。测试可随 $n$ 变。$s^*$ 的选取依赖于子列，未指定预先给定的一点。因 $D$ 任意，所得可选位置在正象限稠密。若只需渐近的任意小幂损失，可取 $d(R)=\log(2+R)$。

先说明在任意内部更小的开盒 $D'\Subset D$ 上，(8) 的正下界和普通图 $N$ 的上盖能同时取与 $D'$ 无关的常数。把 $f_1,f_2$ 的 $k$ 支撑保持在固定紧带，$b$ 支撑取在 $D'$ 的两轴投影内。两枚理想单簇波在任意固定阶平移图中的范数由原 $D$、固定 $z$ 和该阶数上盖，因为 $2ab=H+k^2$。窄窗可能放大外部导数，此处只对普通平移动量给统一上盖。局部测试可同时在 $\mathcal G$ 及任意给定有限阶平移图逼近。事实上，先作原来的 $\mathcal G$ 逼近。再在 $a$ 的负向内平移、$b$ 的正向内平移各作紧支光滑的近似单位卷积。固定卷积后底空间逼近给所有平移图逼近，由 $k^2\le2ab$ 即可。窄卷积在 $\mathcal G$ 的收敛按[光面迹图的末节](flux.md#压力的图延拓)及 $b$ 的强对易。若要求每簇含若干次 $\partial_b$，可先用这些导数的图稠密性，随后磨光。最后对第二簇取足够窄的推进高斯，在各所需图中仍可逼近。

展开 $H^j x_R$ 为平移多项式在两簇的 Leibniz 和，各项的底空间范数极限是两单簇普通范数之积，由普通聚类和高斯尾截断。故逼近取得足够好后，在给定 $D'$ 上可以找到一枚固定两簇测试及 $R_0$，使对所有 $R\ge R_0$ 有
$$
      \mathcal J(E_{D',R}x_R,E_{D',R}x_R)\ge c_0,\qquad
                          N(x_R)\le C_0 ,
$$
其中 $E_{D',R}$ 按 (2) 取矩形谱投影，$c_0>0,C_0<\infty$ 与 $D'$ 无关，$R_0$ 和测试可以依赖该盒。这里用锐窗版 (1) 和单簇图逼近。没有把 $x_R$ 的算子代表范数当成对所有阶段一致。

在第 $n$ 阶段，选上述 $D'$，把它划为有限个边长小于 $\delta(R)$ 的互斥小盒 $B_i$。可用半开盒，记 $x_i=E_{B_i,R}x_R$。$\mathcal J$、$N^2$ 和 (9) 的平方范数都对这些盒精确相加。若
$$
     \sum_{\ell\le n}\|T_{\ell,R}x_i\|^2>d(R)^2 N(x_i)^2 ,
$$
称该盒为坏盒。坏盒的 $N(x_i)^2$ 总和为 $O_n(d(R)^{-2})$，常数在此阶段固定。更重要的是，坏盒的压力总量也趋零。由 (6)–(7)，取 $K$ 包含 $D$ 上 $s_1+s_2$ 的值域，$E_{\rm bad}$ 为坏盒投影之和，
$$
   \left|\sum_{\rm bad}\mathcal J(x_i,x_i)\right|
      =8|\langle (1+H)^2 b E_{\rm bad}x_R,v_{x_R,K}\rangle|
      \le C_n \left(\sum_{\rm bad}N(x_i)^2\right)^{1/2} .
$$
$C_n$ 可依赖阶段而与 $R$ 及盒的细度无关。取 $R=R_n$ 足够大，且大于上一阶段所取值加一。因此至少有一个非零的好盒满足
$$
       \mathcal J(x_i,x_i)\ge\frac{c_0}{2C_0^2} N(x_i)^2 .
$$
取 $w_n=x_i/N(x_i)$。在此盒内部另选下一阶段的开盒，其闭包紧含于原盒内部，再从 (8) 的两枚理想单簇波开始。各阶段选中的盒闭包嵌套，直径趋零，交点即所求 $s^*$。这证 (10)。
