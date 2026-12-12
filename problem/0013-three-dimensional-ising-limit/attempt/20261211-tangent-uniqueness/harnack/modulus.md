# 余图内远端二点的一致连续模与稀疏壳下尾

沿用[内点 Harnack](local.md)的 $T,B_R(o),Q=G_T,G,q$。有限自由图 $T$ 是三维临界最近邻格的任意子图，可逐键减弱，$B_R(o)$ 内完整，$b$ 在盒外。另用全半径的接线臂上界
$$
                         a_s^+\le K\sqrt{q(s)} .                       \tag{1}
$$
该输入不用于 Harnack 常数比较。下文只在普通双无源分量从外壳入内盒时调用它。记 $f(z)=Q(z,b)$，若 $f(o)=0$ 则盒内恒零，以下只论 $f(o)>0$。

**结论。** 对每个 $\epsilon>0$ 有 $L_\epsilon<\infty$，使 $R\ge L_\epsilon r$、$r\ge1$ 时
$$
                \max_{a,c\in B_r(o)} |f(a)/f(c)-1|\le\epsilon .      \tag{2}
$$
常数对盒外删图与远端位置一致，即使 $Q(o,b)/G(o,b)$ 任意小也适用。

令 $\nu_s$ 为 $s\le |v-o|_\infty\le2s$ 上的任意概率，单站质量至多 $C_0/s^3$。在 $ab,0$ 双电流中，取完整根 $K_{ab}$，令
$$
 X_s=\sum_v \frac{\nu_s(v)}{G(o,v)}\mathbf1_{\{v\in K_{ab}\}} .
$$
对每个 $0<\epsilon<1$，存在 $D_0,c_\epsilon>0$，还可依赖 $C_0$。若 $D\ge D_0$，正整数半径满足
$$
 s_1\le R/D,\qquad s_{i+1}\le s_i/D,\qquad s_k\ge D(1+|a-o|_\infty),
$$
则
$$
       \Pr^{ab,0}_T\left(\sum_{i=1}^k X_{s_i}<(1-\epsilon)k\right)
                 \le e^{-c_\epsilon k}.                               \tag{3}
$$
无需把最外壳到边界的余量随 $k$ 增大。证明先用 Harnack 和稀疏删簇排除访问平均接近零，再用二访、三访推出 (2)，最后将同一删簇估计的阈值推到接近一。

## 完整内盒的短腿和访问矩

记 $h_v=G(o,v)$。若 $|u-o|_\infty\le 2s/D$ 而 $s\le |v-o|_\infty\le2s$，$s\le R/D$，则
$$
                  Q(u,v)=h_v(1+O(D^{-1})).                          \tag{4}
$$
原格短移的相对误差用[梯度估计](../higher/fusion.md)。从原格到 $T$ 的绝对损失至多 $C q(R)$，由[完整内盒的六面比较](local.md)和 GKS，且 $q(R)/q(s)\lesssim s/R$。在以下各式中 $D$ 总可取充分大。Harnack 给所有涉及的壳点 $f(v)\asymp f(a)$。

对同一组壳，置
$$
               F_s=\sum_v\nu_s(v) f(v)/f(a)\asymp1 .
$$
若 $s<t<u$ 是所选半径中的三个，则有
$$
 \begin{aligned}
  E X_s &= F_s+O(D^{-1}), & E X_s^2 &\le C,\\
  E X_s X_t &= F_t+O(D^{-1}),&
  E X_s X_t X_u &\le F_u+C/D .                                      \tag{5}
 \end{aligned}
$$
前两项亦适用于单壳，二访项只需两壳。由[一访与二访式](../../20261211-critical-magnetic-path/paper/annulus.tex)，一访权为 $Q(a,i)f(i)/f(a)$。同壳二访使用两种次序的上盖和 $\sup_i\sum_j \nu_s(j)G(i,j)\lesssim q(s)$，后者由行和比较。

异壳二访需要下盖。设 $i,j$ 分属 $s,t$。在普通双无源中删去 $j$ 的完整分量，记 $Q(a,i),f(i)$ 的下降量为 $d_1,d_2$，删点处补零。则
$$
 \begin{aligned}
 f(a)\Pr^{ab,0}_T(i,j\in K_{ab})
   &= Q(a,i)E d_2+ f(i)E d_1-E(d_1d_2),\\
 E d_2 &= Q(i,j) f(j),\qquad E d_1=Q(a,j)Q(j,i).
 \end{aligned}
$$
确实，从一访权减去删簇后的同一乘积期望，正好剔除根避开 $j$ 的记录。后两项之和在 $0$ 与 $f(i)E d_1$ 之间，除以 $h_i h_j f(a)$ 后至多为 $C q(t)/q(s)\le C/D$。首项用 (4)。

再取 $l$ 在 $u$ 壳。若三点全访，则 $b,i,j,l$ 在同一根中。把这四个标签换到第二色，丢掉全访要求，得到
$$
 f(a)\Pr^{ab,0}_T(i,j,l\in K_{ab})
       \le \langle\sigma_a\sigma_i\sigma_j\sigma_l\rangle_T\,
           \langle\sigma_i\sigma_j\sigma_l\sigma_b\rangle_T .
$$
Wick 上盖、(4) 与 Harnack 使第一因子至多为 $h_i h_l(1+C/D)$，第二因子至多为 $h_j[f(l)+C f(a)/D]$。相乘求和得 (5)。此处三壳必须不同，以下会避开同壳三次矩。

## 由外向内逐壳删簇

令 $0<t\le1$。在普通双无源上，按 $s_1,\ldots,s_k$ 顺序，于第 $j$ 壳独立放 Poisson 标点，站 $v$ 的均值为 $t\nu_{s_j}(v)/h_v$。删去碰到标点的完整分量，余图记为 $T_j$，$T_0=T$。已删站上的标点无需处理。写 $g_j=G_{T_j}(a,b)$，并令
$$
      p_j=E g_j/f(a)
            =E_T^{ab,0}\exp\left(-t\sum_{\ell\le j}X_{s_\ell}\right).
$$
这是[完整分量披露恒等式](../../20261211-critical-magnetic-path/paper/reflection.tex)。条件于第 $j$ 步之前的记录，有
$$
 E[g_j\mid T_{j-1}]
       =g_{j-1} E^{ab,0}_{T_{j-1}} e^{-t X_{s_j}} .                  \tag{6}
$$
右边的根在当前余图取样，$h_v$ 始终用原格。若 $g_{j-1}=0$ 则右边按零计。

固定充分大的缓冲倍数 $M$，取 $D$ 远大于 $M$。称第 $j$ 步前 $B_{M s_j}(o)$ 已不完整为坏事件 $\mathcal B_j$。有
$$
 \frac{E[g_{j-1}\mathbf1_{\mathcal B_j}]}{f(a)}
        \le C_{K,M} t\sum_{\ell<j} p_{\ell-1}D^{-(j-\ell)} .        \tag{7}
$$
确实，第 $\ell$ 步前给定余图，$v$ 的普通双无源分量碰 $B_{M s_j}(o)$ 的概率至多为 $C_{K,M} q(s_\ell)^2/q(s_j)$。将缓冲盒用 $O_M(1)$ 个半径 $s_j$ 盒覆盖，逐盒用[普通双无源命中与单端界](../core/hit.md)及 (1)。这只需 $s_\ell\ge D s_j$，即使余图中盒已残缺也成立。标点总数均值至多为 $C t/q(s_\ell)$，所以本步入盒概率至多为 $C_{K,M}t q(s_\ell)/q(s_j)$。再用 $g_{j-1}\le g_{\ell-1}$、并集界和 $q(s_\ell)/q(s_j)\lesssim s_j/s_\ell$，即得 (7)。

先只要求 $M$ 大到能在每个好余图中于第 $j$ 壳用 Harnack 和六面比较。此时 $g_{j-1}>0$ 的好余图中
$$
           c\le E X_{s_j}\le C,\qquad E X_{s_j}^2\le C.                \tag{8}
$$
这是 (5) 的前两项，用 $M$ 代替 $D$，与原图外部无关。对 $p_j$ 归纳有 $p_j\ge \lambda p_{j-1}$，其中 $\lambda=e^{-C}/2$。若此前成立，(7) 的右边至多
$$
             C_{K,M}t p_{j-1}\sum_{d\ge1}(\lambda D)^{-d}
                    \le \eta t p_{j-1}                              \tag{9}
$$
其中 $\eta>0$ 可以预先任取，再增大 $D$。取 $\eta\le1/2$，在好余图上用 (6)、(8) 和 Jensen 即闭合。由 (6)、(8) 及 $e^{-t x}\le1-t x+t^2x^2/2$（$x\ge0$），固定小 $t$ 后得到 $p_j\le(1-c' t)p_{j-1}$，其中 $c'>0$。故有某些 $\alpha,c_1>0$ 使
$$
           \Pr^{ab,0}_T\left(\sum_{i=1}^k X_{s_i}<\alpha k\right)
                          \le e^{-c_1 k}.                           \tag{10}
$$
对任意子列壳同样成立。

## 排除平均偏移

给定 $\delta>0$。存在 $m,D_*$，使当 $D\ge D_*$ 时任意上述壳列中 $|F_s-1|\ge\delta$ 的壳数有统一上界。为证此事，将 $F_s$ 的固定有界范围分割成长度至多 $\tau$ 的小区间。若某一区间内有 $3m$ 枚壳，任取其中一个值 $F$。将这些壳分成三组各 $m$ 枚，组内 $X_s$ 的算术平均分别为 $S_1,S_2,S_3$。由 (5)，记 $\xi=\tau+1/m+1/D$，则
$$
 \begin{aligned}
 E S_i &= F+O(\xi),\qquad E S_i S_j=F+O(\xi)\quad(1\le i,j\le3),\\
 E S_1 S_2 S_3 &\le F+C\xi .
 \end{aligned}
$$
第二矩公式中 $i=j$ 时，对角只用同壳二访。三次项从三个不交组中各取一壳，故没有重壳。置 $Z=\min(S_1,S_2,S_3)$，则由 $\|S_i-S_j\|_2\le C\sqrt\xi$，有
$$
       E Z=F+O(\sqrt\xi),\qquad E Z^2=F+O(\sqrt\xi),\qquad
       E Z^3\le F+C\xi .
$$
所以 $E[Z(1-Z)^2]\le C\sqrt\xi$。由 (10)，$\Pr(Z<\alpha)\le3e^{-c_1 m}$，可取 $0<\alpha<1$。在 $Z\ge\alpha$ 上约去前因子，得到
$$
        E(1-Z)^2\le C\alpha^{-1}\sqrt\xi+3e^{-c_1 m}.
$$
取 $\tau$ 足够小、$m,D_*$ 足够大，得 $|F-1|<\delta$。由于 $F$ 可取区间中任一已选的值，每个含偏移值的区间至多有 $3m-1$ 枚壳。

现用 $a,c\in B_r(o)$ 比较两份 $F_s$，壳点概率取成相同，例如整壳均匀。固定小 $\delta$、大整数 $D$ 后，取 $R/r$ 充分大，可在 $D(1+r)$ 与 $R/D$ 之间选出多于两倍上述偏移壳数上界的整数半径，公比为 $D$。至少一枚壳上的共同均值 $\sum \nu_s f$ 同时与 $f(a),f(c)$ 相差不超过各自的 $\delta$ 倍。取 $\delta$ 充分小得到 (2)。

## 提高下尾阈值

重做 (6)–(9)。这次增大 $M$ 使 (2) 在每个好余图中给出 $f_{\rm rem}(v)/f_{\rm rem}(a)\ge1-\epsilon/8$，其中 $v$ 是当前壳点，$f_{\rm rem}=G_{T_{j-1}}(\cdot,b)$ 且 $g_{j-1}>0$。再以 (4) 控制短腿，使 (8) 的首个下界变为 $1-\epsilon/4$。上界和第二矩不变。固定小 $t>0$ 使 $Ct/2\le\epsilon/4$，在 (9) 取 $\eta\le\epsilon/4$ 并相应增大 $D$。于是
$$
       p_j\le [1-t(1-\epsilon/2)(1-\epsilon/4)]p_{j-1}
            \le e^{-t(1-3\epsilon/4)}p_{j-1}.
$$
指数 Markov 不等式即给 (3)，$c_\epsilon=t\epsilon/4$。

本论证只在 (7) 使用 (1)，未用全尺度平方泡界。若只在部分尺度有 (1)，(10) 和偏移壳数上界仍对这些尺度有效。为了在任意好余图上重用 (2) 得到 (3)，本文取全尺度的 (1)。

## 盒外增强时需要的比较

允许在 $B_R(o)$ 的内边界及其外部另接任意有限铁磁图。所有碰到 $B_{R-1}(o)$ 的键仍须恰为原格键且强度不变。只要下列估计对初始图及后续每个含完整缓冲的余图一致成立，(2)、(3) 的证明不变。此处用 $\rho$ 表示当前完整缓冲的半径。

* 远端二点在 $B_{\rho/L}(o)$ 内有 Harnack 常数比较。
* 对 $i,j\in B_{\rho/2}(o)$ 有 $|Q(i,j)-G(i,j)|\le Cq(\rho)$。这同时给出 (4) 与同壳二访的行和上界。
* 在揭出早先的标记分量后，对任一仍在的标点 $w$，$d=|w-o|_\infty$，$C_M s\le d\le 2R/D$，普通双无源分量碰 $B_{Ms}(o)$ 的概率至多为 $C_M q(d)^2/q(s)$。此项即使内盒不完整也需要，只用于 (7)，可先接线再用 GKS 回到初始图。

最后一条的比较是在初始完整半径 $R$ 下使用。若要在每个好余图上另行调用 (2)，则把当前完整半径当作新的初始半径。
