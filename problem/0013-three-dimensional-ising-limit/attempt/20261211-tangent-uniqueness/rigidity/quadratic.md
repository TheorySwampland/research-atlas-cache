# 任意有号二次磁窗的高斯投影下界

固定三维最近邻临界零场无限自由态。记 $G$ 为二点，$g$ 为谱密度，$d_*k=(2\pi)^{-3}d^3k$。取任意有限支撑实对称核 $B=(B_{xy})$，写
$$
 \begin{aligned}
 L_B&=\sum_{x,y}B_{xy}\big(\sigma_x\sigma_y-G(x-y)\big),\\
 \mathcal N(B)^2
   &=\inf_{a}\|(G^{1/2}\otimes G^{1/2})(B-\operatorname{diag}(a))\|_2^2 .
 \end{aligned}
$$
下确界中的 $a$ 是全格上任意有限支撑实权。范数按 $G\otimes G$ 的二次型取值。若换成具有相同二点的中心高斯场，则扣去全部单点中心化平方的最佳线性预测后，二次磁窗的剩余方差恰为 $2\mathcal N(B)^2$。

**定理。** 存在绝对常数 $c>0$ 使
$$
                  \boxed{\quad E L_B^2\ \ge\ c\,2\mathcal N(B)^2 .\quad} \tag{1}
$$
这给[有限图猜测](../quadratic/reduction.md)在原无限格上的常数版，未给出最优常数 $1$ 或额外的逐边增益。本页保留 $B$ 两条腿上的符号。主要输入是[双侧严格滑动界](upper.md)、[小分歧簇稿](coercive.md)与[内外相对混合](../fk/mixing.md)。

## 两种颜色的簇

取两份独立原格自旋 $\sigma,\tau$，令 $Y=(\sigma+\tau)/2$，$Z=(\sigma-\tau)/2$。在两种域内分别按双倍耦合作 FK 分簇，记两种簇为 $C,D$。由给定分区和实键后的独立赋号，以及 $B$ 对称，
$$
       E L_B^2=\tfrac12 E(\sigma^\top B\sigma-\tau^\top B\tau)^2
                         =8 E\sum_{C,D} B(C,D)^2,\qquad
       B(C,D)=\sum_{x\in C,y\in D}B_{xy}.                            \tag{2}
$$
对给定的两类有限连通集，若
$$
   C\cap D=\varnothing,\qquad
     \operatorname{dist}(C,D)\ge A\max\{\operatorname{diam} C,
                                              \operatorname{diam} D\} \tag{3}
$$
且 $A$ 足够大，则它们同时是指定颜色完整簇的概率，至少为两事件概率乘积的固定正倍数。的确，当较大直径为 $s\ge1$，每个事件只用其某个点周围半径 $s+1$ 内的两份自旋和独立开键随机数。按[相对混合](../fk/mixing.md)比较两个这样的内记录，先逐副本使用再取乘积即可。当两者均为单点，有限能量及关闭出边直接给正下界。故可在 (2) 中只保留满足 (3) 的簇对，并下盖到取自两次**独立试验**的相应期望。以 $E_\otimes$ 记独立试验。

## 对偶与混合 Hardy 估计

在核空间中置
$$
     \mathcal E_2(v)=\int_{\mathbb T^3\times\mathbb T^3}
                   \frac{|\widehat v(k,l)|^2}{g(k)g(l)}\,d_*k\,d_*l.
$$
写 $\mathcal E_x,\mathcal E_y$ 为仅在一个变量上使用逆能量，另一变量用普通平方和。与[单窗对偶 (5)](coercive.md#逆能量和-hardy-界)相同，
$$
               \mathcal N(B)^2=\sup_{v\ne0,\ v(x,x)=0}
                                \frac{|\langle B,v\rangle|^2}
                                     {\mathcal E_2(v)},              \tag{4}
$$
只需取有限支撑实核。确实，逐对角点取值在能量中连续，限制空间的稠密性只需在两个变量上各乘同一个光滑大截断。单变量截断算子一致有界，张量积后仍然如此，且保留对角零值。

令 $\chi_r=\sum_{|x|_\infty\le r}G(x)$，$p_-,p_+$ 满足
$$
        c(s/r)^{p_-}\le\chi_s/\chi_r\le C(s/r)^{p_+},
           \quad s\ge r\ge1,\quad 3/2<p_-<p_+<2 .
$$
对 $v(x,x)=0$，有
$$
               \sum_{x\ne y}\frac{|v(x,y)|^2}{\chi_{|x-y|}^2}
                                       \le C\mathcal E_2(v).         \tag{5}
$$
固定总动量 $p$，置 $V_p(k)=\widehat v(k,p-k)$，则
$$
         \sum_y e^{-ip\cdot y}v(y+z,y)
          =\int (e^{ik\cdot z}-1)V_p(k)\,d_*k .
$$
扣去一使用了对角零值。按二幂 $r\ge1$ 分成 $|k|\asymp1/r$ 的壳 $I_r$，最高频并入首壳。由[谱比较][scale]和 $p_+<3$，
$$
       \int_{I_r} g(k)g(p-k)\,d_*k\lesssim r^{-3}\chi_r^2 .
$$
第一因子至多 $C\chi_r$，第二因子在任意半径 $C/r$ 球内的积分至多 $C' r^{-3}\chi_r$，由向小频率分壳求和得到。置
$$
           a_r(p)^2=\int_{I_r}\frac{|V_p(k)|^2}{g(k)g(p-k)}\,d_*k .
$$
对 $d\le |z|<2d$，用 Cauchy 后取这壳的 $\ell^2_z$ 范数并除以 $\chi_d$，结果至多
$$
             C\sum_r (d/r)^{3/2}
                    (\chi_r/\chi_d)\min(1,d/r)\,a_r(p).
$$
$r\le d$ 时系数至多 $C(r/d)^{p_--3/2}$，$r\ge d$ 时至多 $C(d/r)^{5/2-p_+}$。这是可和的二幂卷积。在 $d$ 上取平方和并对 $p$ 积分即得 (5)。这里需要下指数严格超过 $3/2$，它控制大物理半径与小频率半径的错开。

## 截到离对角的各尺度

取非减 Lipschitz 函数 $\xi$ 在 $[0,1]$ 为零、在 $[2,\infty)$ 为一。记 $d_l=2^l$，
$$
   \phi_l(z)=\xi(2|z|/d_l)-\xi(|z|/d_l),\qquad
   v_l(x,y)=\phi_l(x-y)v(x,y),\qquad l\ge0 .
$$
于是 $v=\sum_l v_l$。要用到
$$
 \sum_l\left(\mathcal E_2(v_l)
          +\frac{\mathcal E_x(v_l)+\mathcal E_y(v_l)}{\chi_{d_l}}
          +\frac{\|v_l\|_2^2}{\chi_{d_l}^2}\right)\le C\mathcal E_2(v). \tag{6}
$$
取 $\xi$ 光滑，截断中的模长用欧氏范数，使二阶差分可用。本文其余最大范数的固定倍径界不变。

给出 (6) 的细节。按[单变量差分等价式 (4)](coercive.md#逆能量和-hardy-界)，令
$$
      J(h)=\sum_{s=2^j\ge1,\ |h|\le s}\frac1{\chi_s s^3}.
$$
$\mathcal E_x$ 等价于 $\sum_{x,y,h} J(h)|\Delta_h^x v|^2$，$\mathcal E_2$ 等价于用 $J(h)J(k)$ 求混合差分 $\Delta_h^x\Delta_k^y v$ 的平方和。写 $d(z)=1\vee|z|$，$b(z)=1/\chi_{d(z)}$。以下三项界均为绝对常数
$$
 \begin{aligned}
  \sum_h J(h)\sum_l|\Delta_h\phi_l(z)|^2 &\lesssim b(z),\\
  \sum_h J(h)\sum_l\chi_{d_l}^{-1}|\Delta_h\phi_l(z)|^2
                                                 &\lesssim b(z)^2,\\
  \sum_{h,k}J(h)J(k)\sum_l|\Delta_h\Delta_k\phi_l(z)|^2
                                                 &\lesssim b(z)^2.   \tag{7}
 \end{aligned}
$$
第一项用 $\sum_l|\Delta_h\phi_l(z)|^2\lesssim\min(1,|h|^2/d(z)^2)$ 及 $p_+<2$。第二项在 $|h|\le d(z)/8$ 额外付 $C b(z)$。余部的截断差平方带权和至多 $C[b(z)+b(z+h)]$。用
$$
  \sum_{|h|>d(z)/8}J(h)\lesssim b(z),\qquad
  \sum_{|h|>d(z)/8}J(h)b(z+h)\lesssim b(z)^2.
$$
后一界由任意半径 $s$ 球上 $\sum b\lesssim s^3/\chi_s$ 与逐壳求和得到。在第三项的 $|h|,|k|\le d(z)/8$ 部分，混合差分平方和至多 $C|h|^2|k|^2/d(z)^4$。在 $|h|>d(z)/8$ 的部分，先用第一项对 $k$ 求和，费用至多 $C[b(z)+b(z+h)]$，余下刚才已证。$k$ 大的部分同理。

展开 $\Delta_h^x\Delta_k^y(\phi_l v)$。两差分均落在 $v$ 上时用截断的有限重叠。均落在截断上时用 (7) 第三项，再用 (5)。若只有 $x$ 差分落在截断上，典型和为
$$
  \sum_{x,y,k}J(k)|\Delta_k^y v(x,y)|^2 b(x-y-k).
$$
固定 $y,k$，对 $x$ 变量用[单点 Hardy 界](coercive.md#逆能量和-hardy-界)。该界在余维三无需任何零值限制，中心取 $y+k$。再对 $y,k$ 求和即由 $\mathcal E_2(v)$ 支付。另一交叉项同理。对单变量 $\mathcal E_x(v_l)/\chi_{d_l}$，差分落在截断上时用 (7) 第二项及 (5)，落在 $v$ 上时用 $y$ 变量的单点 Hardy 界。$\mathcal E_y$ 对称，末项直接用 (5)。从而 (6) 成立。

## 使用两份紧支卷积

取[小分歧簇稿 (6)–(9)](coercive.md)中的分带 $s_i=D_0^i$、簇核 $K_i$、质量 $m_i\asymp\chi_{s_i}$ 和概率卷积 $P_i=K_i/m_i$。第零带只有单点簇，$P_0=I$。对每个 $l$，选最大 $J_l\ge1$ 使 $s_{J_l}\le c_A d_l$，没有则用 $J_l=0$。以 $P_{<i}=P_0\cdots P_{i-1}$，置
$$
     W_{l,i}=P_{<i}(I-P_{i+1})\quad(i<J_l),\qquad
     W_{l,J_l}=P_{<J_l}.
$$
每个变量分别有 $I=\sum_{i\le J_l} P_i W_{l,i}$。取
$$
       w_{ij}=\sum_{l:\ i,j\le J_l}
                    (W_{l,i}\otimes W_{l,j})v_l .
$$
有
$$
        v=\sum_{i,j}(P_i\otimes P_j)w_{ij},\qquad
        \sum_{i,j}\frac{\|w_{ij}\|_2^2}{m_i m_j}
                                  \lesssim\mathcal E_2(v).         \tag{8}
$$
为核验费用，在每个变量中，
$$
        \sum_{i\le J_l}\frac{|\widehat W_{l,i}(k)|^2}{m_i}
                  \lesssim \frac1{g(k)}+\frac1{\chi_{d_l}}.
$$
这正是单窗稿所用的乘子上盖。两式相乘后由 (6) 支付。每个变量的支撑扩张至多 $2s_{J_l}$，若 $J_l=0$ 无扩张，因此固定 $i,j$ 时的 $l$ 求和只有有界重叠。且先固定足够小的 $c_A$ 后，若第 $i$ 带的 $C$ 与第 $j$ 带的 $D$ 满足 $w_{ij}(C,D)\ne0$，必有 (3)。特别地当 $J_l=0$，$v_l$ 仍在对角取零，故这两个单点簇必在不同站。

对任意 $B$，由两份分带核的定义，
$$
  \langle B,v\rangle
       =\sum_{i,j}\frac1{m_i m_j}E_\otimes
               \sum_{C\text{ 第 }i\text{ 带},\,D\text{ 第 }j\text{ 带}}
                                     B(C,D)w_{ij}(C,D).
$$
用 Cauchy。第一项的平方和只计一次各满足 (3) 的簇对，由 (2) 及相对比较至多 $C E L_B^2$。第二项的平方和为
$$
       \sum_{i,j}\frac{\langle w_{ij},(P_i\otimes P_j)w_{ij}\rangle}
                         {m_i m_j}
                     \le \sum_{i,j}\frac{\|w_{ij}\|_2^2}{m_i m_j}.
$$
故 $|\langle B,v\rangle|^2\le C E L_B^2\,\mathcal E_2(v)$，由 (4) 即为 (1)。

## 连续场

任取实际切线 $X$，以 $s(k)$ 表示其二点谱。取实对称 $B\in C_c^\infty(\mathbb R^3\times\mathbb R^3)$，将 $X\otimes X$ 对 $B$ 的测试减去均值，记为 $L_B(X)$。则
$$
  E L_B(X)^2\ge 2c
      \inf_a\int_{\mathbb R^3\times\mathbb R^3}
               |\widehat B(k,l)-a(k+l)|^2 s(k)s(l)\,d_*k\,d_*l .    \tag{9}
$$
可对全部可测函数 $a$ 取下确界。该式在任何整体常数规范下不变。特别地，任何非零的实对称光滑紧支核均有严格正的方差。

为证，使用 $X_R(f)=(R^3\chi_R)^{-1/2}\sum_x f(x/R)\sigma_x$ 规范，取格上 $B_R(x,y)=B(x/R,y/R)/(R^3\chi_R)$。左边由 Wick 一致矩上盖与场收敛传极限，可先作张量积逼近。右边在 $R\mathbb T^3$ 上写频率变量 $k,l$，核为 $R^{-6}\sum_{x,y} e^{-i(kx+ly)/R}B(x/R,y/R)$，谱为 $g(k/R)/\chi_R$。对角补偿的 Fourier 变换只依赖总动量 $p=k+l$。先把 $p,k$ 限在固定有界盒，再允许每个 $p$ 独立选取任意常数，右边只会变小。对每个 $p\ne0$，按 $k$ 积分的带权最佳常数及最小误差由支配收敛取得极限，因为有限盒上的上盖 $C(1+|k|^{-2})(1+|p-k|^{-2})$ 可积。对 $p$ 用 Fatou，再让盒穷竭全空间。固定 $p\ne0$，权的全积分有限，这由 $p_->3/2$ 在高频处保证。故最小平方误差递增至全空间值，得到 (9)。若右边为零，则 $\widehat B(k,p-k)$ 对几乎每个 $p$ 是 $k$ 的常数，Schwartz 衰减迫使它为零。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
