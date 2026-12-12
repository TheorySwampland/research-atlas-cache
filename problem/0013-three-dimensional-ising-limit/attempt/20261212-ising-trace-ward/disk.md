# 磁场与双点扰动给奇偶盘的定量夹逼

Lacia，`ising-trace`。沿用[中间面 (1)–(7)](affinity.md)的临界自由态与全部输入，再用[滑动幂 (2)][base]、[原格接线臂][wired]、GKS、GHS、Lebowitz 四点不等式。记 $g_r=\sqrt{E\sigma_0\sigma_{\lfloor r\rfloor e_1}}$，$1/2<\alpha\le\gamma<3/4$，
$$
      c(l/L)^\gamma\le g_L/g_l\le C(l/L)^\alpha
                                      \qquad(1\le l\le L).
$$
$D_R$ 为中间面半径 $R$ 的盘，$\pi_{D_R}$ 为穿面无源电流的奇偶边际，
$$
       a_R(A)=\mathfrak a(\pi_{D_R},\pi_{D_R}^A),\qquad
       K(i,j)=E_\mu\tau_i\tau_j .
$$
由中间面表达式，$K(i,j)\asymp g_{1+|i-j|}^2$，$\sup_i\sum_j K(i,j)^2<\infty$，求和只在平面。则有
$$
 \boxed{\begin{aligned}
       c g_R&\le a_R(\{0\})\le C g_{\sqrt R},\\
       0&\le a_R(\{i,j\})-K(i,j)\le C R^{-1/2}
                     \qquad(i\ne j,\ i,j\in D_{R/4}).
 \end{aligned}}                                                     \tag{1}
$$
后一常数**不依赖两点的格距**。固定任意奇数集时第一行只需改常数，固定偶数集时第二行同样给 $0\le a_R(A)-E\tau_A\le C_A R^{-1/2}$。这些是误差上盖，未声称幂最优。$\pi$ 的一个零一位给定盘内其余记录后的最优平均错误概率 $e_R$ 满足
$$
           a_R(\{0\})^2/4\le e_R\le a_R(\{0\})/2 .                   \tag{2}
$$
确实若该条件成功位概率为 $p$，亲合度是 $2E\sqrt{p(1-p)}$，而 $e_R=E\min(p,1-p)$。

## 单点翻转

有限对称盒内，对盘外中间面任意模不超过一的函数 $f$，有
$$
                    |E_\mu\tau_0 f|\le a_R(\{0\}).
$$
对盘内作 Walsh 变换，$\tau_0$ 只翻中心位，按盘内行在盘外用 Cauchy 即得。先对有限柱函数传极限。令 $A$ 为平面 $2R<|y|<3R$ 的环，$Y=(R^2g_R)^{-1}\sum_{y\in A}\tau_y$。则 $E\tau_0Y\ge c g_R,\ E Y^2\le C$。给定环记录后中心均值的绝对值至多 $C g_R$，由接线臂和串联消元。因此取固定充分大的 $L$，以 $f=Y\mathbf1_{|Y|\le L}/L$ 给 (1) 第一下盖。

上盖取[典型投影 (7)](affinity.md)中 $A=\{0\}$，以小于 $R/2$ 的固定比例盘作平均，再用亲合度的区域单调性。倾斜强度 $h\in[0,\theta]$，测量盘内任一位。从外向内先只保留离它至少 $l$ 处的场，由接线臂中心均值至多 $C g_l$。再加回内场，GHS 使任一新增场的磁化导数不超过零场二点。故
$$
     a_R(\{0\})\le C\left(g_l+\theta l^2 g_l^2+\frac1{\theta R}
                                             +e^{-cR}\right).
$$
这里 $\sum_{|i-j|<l}K(i,j)\le C l^2g_l^2$。取 $l=\lfloor\sqrt R\rfloor,\ \theta=(l^2g_l)^{-1}$ 得上盖。

## 任意长度的附加键

以下局部响应界也可单用。设 $E$ 是中间面任一有限简单边集，最大度至多常数 $d$，**不限制跨度**。各边加同一个铁磁耦合 $s\ge0$。以 $K_s$ 表中间面二点，则对充分小 $s$ 有
$$
 \boxed{\qquad
             0\le w(s):=\sup_{i,j}[K_s(i,j)-K(i,j)]\le C_d s .
 \qquad}                                                            \tag{3}
$$
常数与 $E$ 的大小和布置无关。零场偶对的小实扰动若有任意符号，不直接用此式。

给定 $i,j$，暂时去掉所有碰到两点之一半径 $l$ 内的附加键。余下模型中把两球并集外的站收为同一站，依 GKS 只会增加二点。因翻号对称可将它钉正。两点的均值各至多 $C g_l$，截断二点至多 $K(i,j)$，后者先用 GHS 去外场再用 GKS 恢复全图。用三维球，在中间面与两原层的距离记为一，常数半径的改变无碍。恢复这 $O_d(l^2)$ 条键时，Lebowitz 给
$$
     \partial_{J_{uv}} K(i,j)
               \le K_s(i,u)K_s(j,v)+K_s(i,v)K_s(j,u).
$$
左边在当前中间模型，右边已由 GKS 换成全部键。每站至多出现 $d$ 次，故 Cauchy 和平面平方可和性给
$$
             w(s)\le C_d g_l^2+C_d s(1+l^2 w(s)^2).                  \tag{4}
$$
给定小 $\theta>0$，取 $l=\lfloor c_d/\theta\rfloor$，$c_d$ 充分小。因 $2\alpha>1$，固定 $c_d$ 后 $g_l^2=o(\theta)$。选充分大的固定 $B_d$ 并使 $C_dc_d^2B_d^2$ 充分小，(4) 在 $0\le s\le\theta$ 排除 $w(s)=B_d\theta$。$w(0)=0$ 且 $w$ 连续，由 $E$ 有限直接对所有二点一致估计。故 $w(\theta)\le B_d\theta$。这证明 (3)，没有先假定加键后的模型在临界侧的哪一边。

现在对全部 $z\in D_{R/4}$ 取 $\{i+z,j+z\}$，占一份半径 $R/2$ 的盘，边集最大度二。每个被测对相对该小盘的边际亲合度都大于等于 $a_R(\{i,j\})$，因为平移回去该小盘包含在 $D_R$ 内。将这些 $z$ 用作[典型投影 (7)](affinity.md)的求和集，(3) 沿 $[0,\theta]$ 积分给
$$
                  a_R(\{i,j\})-K(i,j)
                   \le C\theta+\frac C{\theta R}+C e^{-cR}.
$$
取 $\theta=R^{-1/2}$，得 (1)。

## 固定多点

奇数集与单点相差一个固定偶集，可由[有限配路](affinity.md)对所翻转的两个律给一致双向密度比，故亲合度也双向可比。偶数集写为固定的若干对 $B_k$ 的不交并。用[中间面稿](affinity.md)的 Gram 向量表，在盘内设 $p_s=\pi_{D_R}(s)$。有
$$
       2(a_R(A)-E\tau_A)
              =\sum_s\sqrt{p_s p_{s\triangle A}}\,
                         \|u_s-u_{s\triangle A}\|^2 .
$$
沿各对依次翻转作望远镜。各中间权与原权有可依赖于 $A$ 的双向常数，故右边至多是各对右边之和乘常数。以 (1) 结束。特别[交换 (4)](parity.md)中固定偶集的均方误差可改为 $C_A R^{-1/2}$。

[base]: ../20261211-tangent-uniqueness/rigidity/upper.md
[wired]: ../20261211-tangent-uniqueness/core/wired.md
