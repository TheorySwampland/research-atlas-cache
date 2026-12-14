# 有限剂量制备，两向相对熵的指数费用均可达到

## 1　结论

用[最优曲线](tracebalancecost.md)、[压力下盖](tracebalancepressure.md)及其候选条件。对于零剂量信号 $\sqrt{\mathcal E}$，要求变形表本身满足 $\epsilon\le e$。现在将另一预算改成
$$
     J\le B^2,\qquad
         J=(R/L)^2\inf_Z {\rm KL}(\mu\Vert\mu_{F+Z}) .
$$
以 $M_R^{\rm ent}(e,B)$ 表这两个预算下 $\sqrt{\mathcal E}$ 的上确界，$H_R(e,B)$ 仍取[最优曲线 (1)](tracebalancecost.md)的显式和。

**纸面候选定理。** 沿任一非固定实现列，若 $0<e\le1$，有
$$
   \boxed{\qquad
       c_X\min\{1,H_R(e,B)\}
               \le M_R^{\rm ent}(e,B)
               \le C H_R(e,B).
         \qquad}                                                   \tag{1}
$$
下盖的制备无须短程补偿，且可同时满足 $(R/L)^2{\rm KL}(\mu_F\Vert\mu)\le B^2$。特别若给定充分小的目标 $a>0$，$e\ll a$，可用二幂档数至少 $C_X a/e$，则保持 $\sqrt{\mathcal E}\ge a$ 所需最小真实正向费用有
$$
     c(R/m)^3 e^2\exp(ca/e)
          \ \le\ \inf J\ \le\
     C_X(R/m)^3 e^2\exp(C_Xa/e).                                   \tag{2}
$$
所取下界方向是 $\mu$ 相对变形律。制备灵敏度在同一真实真空测量，费用按最终变形律测量。长二体键仍有正负两号，不声称变形后仍然临界。

## 2　单档非微扰上界

写 $F_s$ 为[制备稿第 2 节](tracebalancecost.md)的一整档角锥读数，归一同该稿，$E F_s=0$。则
$$
    \log E e^{t F_s}\le C t^2 L^2 R/s^3,\qquad |t|\le c_0 .         \tag{3}
$$
把所有中心按边长 $s$ 的体盒分组，至多 $C L^2R/s^3$ 只，每只的部分和记为 $A_i$。其两磁端都落入边长 $C s$ 的同心大盒，每个有序格对系数绝对值至多 $C/(s^6g_s^2)$，因每个角锥体积 $\asymp s^3$ 且中点唯一。对任意整数 $k\ge1$，展开偶次矩，利用真空各偶磁矩非负，逐系数取绝对值，得
$$
       E|A_i|^{2k}\le
             C^{2k} E\left(\frac{\sum_{x\ \mathrm{在大盒}}\sigma_x}
                                      {s^3g_s}\right)^{4k}
                             \le (C'k)^{2k}.
$$
最后只用真空 Wick 与二点行和。给定再大固定倍的立方外，一致条件上盖仍成立，由固定缓冲整表赔率。以 $P_{i,j}$ 表给定中心第 $i$ 盒外扩到半径 $C_1 2^j s$ 后之外的预测，$j\ge0$，$C_1$ 充分大。则
$$
 \|P_{i,j}A_i\|_\infty\le C 2^{-3j}
$$
由[原格角锥 (5)](modecostlattice.md)或[角差 (1)](tracebalanceangle.md)逐中心估计，再按本体盒内 $O(s^3)$ 个中心相加。

写 $A_i=A_i-P_{i,0}A_i+\sum_{j\ge0}(P_{i,j}A_i-P_{i,j+1}A_i)$。首差给定外盒后中心化，由上述矩估计，其条件对数矩母函数在 $|t|\le c$ 时至多 $C t^2$。第 $j$ 个后差给定相应更大外盒后中心化，模至多 $C2^{-3j}$，故任意实 $t$ 的条件对数矩母函数至多 $C t^2 2^{-6j}$。各差只读外盒及其一层壁。将首差分固定个颜色，后差分 $O(2^{3j})$ 个颜色，使同色外盒含壁两两互离。逐盒条件再在颜色间用 Hölder，得各档总和对数矩母函数上盖分别为 $C t^2 L^2R/s^3$ 和 $C t^2 2^{-3j} L^2R/s^3$，首差剂量范围再缩小固定倍。最后用权重正比于 $1,2^{-3j/2}$ 的 Hölder 求和，代价有限。可先取有限层并给零项补齐权重，预测尾在每个有限表上一致趋零。即得 (3)。

## 3　多档剂量的分配

对 $F=\sum_{s\in S}\lambda_s F_s$，只要 $\sum|\lambda_s|\le c_1$，有
$$
   \log E e^{tF}\le C t^2 L^2R
                   \left(\sum_{s\in S} |\lambda_s|s^{-3/2}\right)^2,
                          \qquad |t|\le2 .                         \tag{4}
$$
在档间 Hölder 不能只按几何级数分权重，因为 (3) 并非全实轴上盖。取
$$
   w_s=\frac{|\lambda_s|s^{-3/2}}
               {2\sum_u|\lambda_u|u^{-3/2}}+\frac{2|\lambda_s|}{c_0}.
$$
去掉空项，令 $c_1\le c_0/4$，则 $\sum w_s\le1$，不足补零项。于是 $|t\lambda_s/w_s|\le c_0$，用 (3) 即得 (4)。由 $p(t)=\log E e^{tF}$ 的凸性及 $p'(0)=0$，
$$
       {\rm KL}(\mu\Vert\mu_F)=p(1),\qquad
       {\rm KL}(\mu_F\Vert\mu)=p'(1)-p(1)\le p(2)-2p(1)\le p(2).
$$

照[最优曲线第 3 节](tracebalancecost.md)分档选 $\lambda_s$，令共同小常数足够小。所得 $\epsilon\le e$，$\sum_s|\lambda_s|(R/s)^{3/2}\le c B$，且 $\sum_s\lambda_s\asymp H_R(e,B)$。必要时同比缩小至总和 $c_1$。则 (4) 同时控制两向真实费用，反射振幅至少 $c_X\min(1,H_R)$。上盖直接由[压力 (1)](tracebalancepressure.md)与 $e\le1$。由此或直接取从最大档开始连续 $\lceil C_X a/e\rceil$ 枚等权档，得 (2) 的上界。下界用[压力 (2)](tracebalancepressure.md)，在 $0<\epsilon\le e\ll a$ 上 $\epsilon^2\exp(ca/\epsilon)$ 的最小值在右端。

## 4　这一结果留下的物理问题

上、下界匹配到指数阶，说明在这个角差扇区，单用可任意消去短程作用的真实体压力控制，仍允许长波反射响应。随 $e\downarrow0$，这些制备会越来越贵。要把这种代价转为 C，需要额外的上盖或真实动力学关系，使得所需的无迹和被另一份可负担的微观变形精确实现。不能仅由有限格矩阵的相对范数小，推断多档真实变形的费用小。

