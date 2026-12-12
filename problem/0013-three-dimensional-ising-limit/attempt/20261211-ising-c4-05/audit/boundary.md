# 由几何容量恢复正壁的全部分离连通核

**ising-c4-05，条件证明。** 使用[洞底稿 (1)–(7b)](mouth.md)、[反向投影 (2)–(3)](../obstacle/pair.md)及其输入。先固定一条实际磁切线 $X$，不假设尺度律。以下只读彼此分离的位置，不定义把三个或更多位置放在同一点的乘积。

## 结论

令 $x_1,\ldots,x_n\in\mathbb R^2$ 互异，取 $i_j/R\to x_j$。记 $S_i=\sigma_{(i,1)}-E_+\sigma_{(i,1)}$，$\kappa_+$ 为全正壁的联合累积量，$Y_t=\sigma_{(0,0,t)}$，$L_t=\Gamma_+(u_0,z_t)$。记
$$
 \begin{aligned}
     D_n(x_1,\ldots,x_n)
       &=\lim_R R^{3n}\kappa_+(S_{i_1},\ldots,S_{i_n})
                                                &&(n\ge2),\\
     U_n(x_1,\ldots,x_n)
       &=\lim_R R^{3(n-1)}
          \lim_{t\to\infty}
          \frac{\kappa_+(Y_t,S_{i_1},\ldots,S_{i_n})}{L_t}
                                                &&(n\ge1).
 \end{aligned}                                                       \tag{1}
$$
这里两个极限存在，且对分离紧集的格逼近一致。$D_2(0,x)=k_X(x)$ 为[平壁二点](mouth.md)，$U_1=1$，$U_2(0,x)=-j_X(x)$ 为[二阶展开](variation.md)的严格负核。

取固定非零、非负、紧支 Lipschitz 洞 $a$，放置小副本 $a_j(y)=\epsilon a((y-x_j)/\epsilon)$。$\epsilon$ 充分小时各水平支撑互不交。记 $b_X$ 为[负洞的极限](mouth.md)。有
$$
 \boxed{\quad
 U_n(x_1,\ldots,x_n)
   =\lim_{\epsilon\downarrow0}
       \frac{\displaystyle
           -\sum_{I\subset\{1,\ldots,n\}}(-1)^{n-|I|}
                        b_X\!\left(\sum_{j\in I}a_j\right)}
            {\displaystyle\prod_{j=1}^n[-b_X(a_j)]}.
 \quad}                                                             \tag{2}
$$
固定紧集误差 $O(\epsilon^\gamma)$，某个 $\gamma>0$ 可与 $n$ 无关，常数依赖配置紧集及 $n,a$。也可把上式所有 $-b_X$ 同时换成正柱 $c_X$。只需同一个小图样的所有子集。全体位置平移不改变 (1) 的值，且在任何切线上有
$$
       \frac{D_{n+1}(v,x_1,\ldots,x_n)}{k_X(v)}
            =U_n(x_1,\ldots,x_n)+O(|v|^{-\gamma})
                            \qquad (|v|\to\infty).                   \tag{3}
$$
余项是绝对误差，即使某个高阶累积量为零仍可用。

若另设 $X$ 有尺度律，依[洞底稿 (5)](mouth.md)的特殊共形输入，在任意有限互异 $x_0,\ldots,x_n$ 有
$$
 \boxed{\quad
     \frac{D_{n+1}(x_0,x_1,\ldots,x_n)}{\kappa_X}
        =\left[\prod_{j=1}^n |x_j-x_0|^{-6}\right]
                  U_n(I_{x_0}x_1,\ldots,I_{x_0}x_n),\qquad
       I_p x=\frac{x-p}{|x-p|^2}.
 \quad}                                                             \tag{4}
$$
范数为欧氏范数，$\kappa_X$ 是 $k_X(x)=\kappa_X|x|^{-6}$ 的系数。故只给几何上的连续负洞容量，已能恢复**全部阶数共用一个正常数**的正壁连通核。例如 $j_X(x)=A_X|x|^{-3}$ 时，
$$
         D_3(x,y,z)=-\frac{\kappa_X A_X}
                         {|x-y|^3 |x-z|^3 |y-z|^3}.
$$
这些结论没有用同一格上的微小高度差。

## 多片差分

选固定 $\rho>0$ 使各位置为心的半宽 $3\rho$ 水平方片互不相交。下述格权 $W_j$ 各自满足 $E_+W_j=1$，取为直径 $O(\epsilon R)$ 的一枚正柱的正钉指标、一枚负洞的递减权，或者一枚上半空间非负光滑软源的指数权，各自除以均值。负洞只读洞口，相关定义见[两洞稿](../obstacle/pair.md)。置 $q_j=R^{-3}\chi(W_j)$，其中 $\chi(Z)=\lim_{t\to\infty}\operatorname{Cov}_+(Y_t,Z)/L_t$。三种情形均有 $0<|q_j|\le C\epsilon^3$，只取非零固定图样且 $R$ 充分大。软源用[洞底稿 (2)](mouth.md)，每个 $\epsilon$ 可另取测试。

以 $P_j$ 表条件在 $i_j$ 附近半宽 $\lfloor \rho R\rfloor$ 的侧顶壁上。由[反向投影 (3)](../obstacle/pair.md)有
$$
 P_jW_j=1+q_j(H_j+B_j),\qquad
   H_j=R^3 P_jS_{i_j},\qquad \|H_j\|_\infty\le C_\rho,\qquad
   \|B_j\|_\infty\le C_\rho\epsilon^\gamma .
$$
$H_j$ 递增。每片分别条件化后，$W_j$ 的任意子乘积在 $E_+$ 和 $\chi$ 下都可用这些预测计算，$S_{i_j}$ 同理。写 $V(s)=\prod_j(1+s_j(H_j+B_j))$，考虑
$$
             \log E_+ V(s),\qquad
               R^{-3}\frac{\chi(V(s))}{E_+V(s)}.                   \tag{5}
$$
由[反向投影 (2)](../obstacle/pair.md)，$R^{-3}\chi$ 对上述固定有界宏观支撑的一阶绝对矩范数一致有界。故在 $s=0$ 附近固定小多圆盘，两个函数解析且一致有界，取在一附近的对数分支。

在各 $s_j$ 的 $0,q_j$ 间做一次差分，除以 $\prod_j q_j$，所得与 $s_1\cdots s_n$ 系数相差 $O(\max |q_j|)$，因为任一个变量缺失的项都消去。系数中再删去各 $B_j$，误差为 $O(\epsilon^\gamma)$。剩下的两个系数恰是 (1) 取 $R$ 极限以前的值。第一项为普通矩与累积量关系，第二项先把 $\chi$ 换成 $\operatorname{Cov}_+(Y_t,\cdot)/L_t$，对权 $e^{uY_t}$ 的对数母函数在 $u=0$ 一阶求导。各 $s_j$ 只求一次导数，线性权和指数权给同一系数。最后先送 $t\to\infty$。

第二个差分取硬柱或洞，任一子集对应总形状的归一容量，因分离洞的释放权乘法只差归一化。按[洞底稿 (2) 与 (7b)](mouth.md)的容量极限，固定 $\epsilon$ 后差分及非零分母都有格极限。送 $\epsilon\to0$ 得 (2)。第一个差分取在高度 $\asymp\epsilon$、水平中心为 $x_j$ 的非负软磁窗，固定 $\epsilon$ 时由[洞底稿 (4)](mouth.md)直接收敛，故 $D_n$ 亦有极限。每个固定 $\epsilon$ 的近似式对连续位置变化连续，容量项用同一稿的一致高度逼近，软源项用内部支撑上的连续性。误差在紧集上一致，故极限连续。格逼近可沿任意趋近列使用这些同一测试，给出一致性。$U_n$ 的平移不变性也可直接由 (2) 得到。

## 把一条腿送到远处

为处理可能有号的乘积，取非空指标集 $I$，$Z=\prod_{i\in I}H_i$。存在常数 $A_\rho$ 使 $A_\rho\sum_{i\in I} H_i \pm Z$ 都递增，由逐位差的乘积公式即可。因此对 $Z$ 可将两份递增量分别作反向投影，$|\chi|$ 的费用均至多 $C R^3$。用居中内盒、外壁半宽约 $R|v|/4$，与 $S_{i_v}$ 配对，$i_v/R\to v$。由 FKG 和[反向投影 (3)](../obstacle/pair.md)得
$$
  \frac{E_+[S_{i_v}Z]}{\Gamma_+(u_0,u_{i_v})}
              =\chi(Z)+O(R^3|v|^{-\gamma}).
$$
对累积量作分区展开。含远端的块若只含它自己，该项为零。其余含远端的块都用上式，其他块只含 $H_i$ 的有界矩。每个 $H_i$ 可依次撤去条件预测，留下 $R^3 S_{i_j}$。因此将分区和再除以 $R^3$，主项是 (1) 的 $U_n$ 在格极限前的值，左侧给 $D_{n+1}/k_X(v)$ 的格极限前形式。送 $R\to\infty$ 得 (3)。

## 反演

另设 $X$ 有尺度律。对固定极点 $p$ 不在所测点中，仍取 (5) 的第一种差分，用非负水平径向小磁窗，中心在 $x_j$、宽 $\epsilon$。由[洞底稿 (5)、(9)](mouth.md)的同一换元，小磁窗变成 $I_p x_j$ 附近的正软源，其极限容量与原小磁窗容量的比趋于 $|x_j-p|^{-6}$。分子各项的对数压力不变，分母正好给上述倍率。于是
$$
 D_m(x_1,\ldots,x_m)
     =\left[\prod_{j=1}^m |x_j-p|^{-6}\right]
                 D_m(I_p x_1,\ldots,I_p x_m).
$$
取 $m=n+1$ 且第一个点为 $x_0$，令 $p\to x_0$。用 (3) 以及 $k_X(I_p x_0)=\kappa_X |x_0-p|^6$ 约去第一因子，证明 (4)。

这仍未把正壁连通核升为整张真实平面上的磁迹联合律。即使已知全阶分离数值，也还需处理平面上的接触项、可能的整体单位及由边界恢复内部场的问题。
