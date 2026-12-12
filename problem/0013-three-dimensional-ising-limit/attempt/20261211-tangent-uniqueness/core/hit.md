# 带外壳避让的折叠命中

以 $Q_r(o)$ 表示最大范数格盒，$a_r^+$ 表示正边界中心磁化，$q(r)=G(re_1)$。设 $r$ 是满足
$$
                        a_r^+\le K\sqrt{q(r)}                        \tag{1}
$$
的任意整数。常数 $K$ 可很大。本页同时在原格及带孔格上使用同一个 $r$。令 $\theta$ 为关于格点坐标面 $\Pi$ 的反射，$o$ 位于正侧，距面 $d$。由一份无源电流折叠得到附面集 $A$，定义沿用[折叠稿](../../20261211-critical-magnetic-path/paper/reflection.tex)。

## 接线与单端

$W=Q_r(o)$，记 $m_W(i)$ 为全正钉住 $W$ 后在 $i$ 的全格磁化。按[多壳磁化预算](../scale/shell.md)，对任意小的固定 $\varepsilon>0$，存在 $s\in[16r,C_{K,\varepsilon}r]$ 使
$$
                     \max_{i\in F} m_W(i)\le\varepsilon\sqrt{q(s)},
               \qquad F=\partial Q_s(o).                          \tag{2}
$$
对任何含完整 $Q_{Lr}(o)$ 的有限原格自由子图 $T$，$L$ 足够大只依赖 $K,\varepsilon$，将 $W$ 收缩为一个自由点 $a$。$m^T_W(i)$ 等于收缩后 $Q(a,i)$ 且不大于全格值。$F$ 内任两点在收缩前后的二点都至少为 $c q(s)$，由完整固定倍盒的[内点比较](../harnack/local.md)，或[六面比较](cold.md)中将距离取为 $s$ 的充分大固定倍并用 $q(Cs)\lesssim q(s)/C$。$c$ 与 $K,\varepsilon$ 无关。

任取 $y$ 在 $Q_s(o)$ 外，$Q(i,y)$ 由钉正后截断协方差与磁化积相加，因 GHS 有
$$
             Q(i,y)\le G_T(i,y)+m^T_W(i)m^T_W(y).
$$
用[分隔估计 (5)](barrier.md)，
$$
 m^T_W(y)\le \frac{2\varepsilon}{c\sqrt{q(s)}}\max_{i\in F}G_T(i,y)
                           +\frac{2\varepsilon^2}{c}m^T_W(y).
$$
取 $\varepsilon$ 为足够小的通用常数，吸收末项，以后 $L$ 只依赖 $K$。取全格极限得到
$$
         m_W(y)\le C_K q(|y-o|_\infty)/\sqrt{q(r)}
                  \qquad(|y-o|_\infty\ge 2Lr).                       \tag{3}
$$

## 同一余图的两个接线盒

再设 $W'=Q_r(o')$，$|o-o'|_\infty\ge 4Lr$，余图 $T$ 含两处完整的 $Lr$ 缓冲。将两盒分别接成自由点 $a,b$，记二点为 $Q$，$g=Q(a,b)$。写 $m_1,m_2$ 为各自单独在 $T$ 中将 $W,W'$ 钉正的磁化。则
$$
              Q(a,i)\le m_1(i)+g m_2(i),\qquad
              Q(b,i)\le m_2(i)+g m_1(i).                            \tag{4}
$$
事实上设 $u_{++},u_{+-}$ 为两盒固定相应符号后的 $i$ 点磁化，$Q(a,i)$ 为 $(u_{++}+u_{+-})/2+g(u_{++}-u_{+-})/2$。前半和是固定第二盒为正时改变第一盒符号的半差，后半差相反。任意共同场背景下的边界影响至多是去掉共同场后的影响，由[外场比较](https://arxiv.org/abs/2107.09243)得出。也可直接在 $T$ 删去两盒后，写两盒正边界对补图的场为 $H,U\ge0$，则 $m_i(H+U)+m_i(H-U)\le 2m_i(H)$，见[场比较 (4)](surface.md)；再以 GKS 恢复第二盒及其键。这样给出 (4)。

在 $F$ 上令 $a_0=\max m_1$、$b_0=\max m_2$。第一项由 (2) 控制；对第二项，在另一处单端估计保留真实余图，得
$$
 b_0\le C_K q(r)^{-1/2}\max_{i\in F,j\in F'} G_T(i,j)
      \le C_K q(|o-o'|_\infty)/\sqrt{q(r)} .
$$
$F'$ 为第二盒选出的壳。再增大 $L$（单端估计常数保持原值）使 $b_0\le\varepsilon\sqrt{q(s)}$。于是[分隔估计 (5)](barrier.md) 给出 $2(a_0+b_0)(b_0+g a_0)/(c q(s))$ 中 $g$ 的系数至多 $4\varepsilon^2/c$。吸收并用[局部 Harnack](../harnack/local.md)于两个完整缓冲内，得到
$$
                 g\le C_K G_T(o,o')/q(r).                            \tag{5}
$$
只需选壳的固定倍数以外再留充分大的常数倍余量，局部 Harnack 不要求两个缓冲之间有完整通路。

## 从接线二点到命中

当 $o'=\theta o$ 且 $T$ 对称时，折叠命中 $W$ 的概率至多为 (5) 左边。沿 $W$ 和 $W'$ 内原有键镜像同步加键，披露整个附面记录。若没碰 $W$，被揭内权和外出零边不含这些键，补图的配分与原图配分的比随增键非增（对数导数和 GKS）。因此命中率非减。两盒各取一棵内部生成树，沿树键送强度至无穷。每条树键在无源电流中给定奇偶后为空的概率至多 $1/\cosh J$，故命中任一站和命中中心的概率差趋零。中心的附面概率正是两中心的镜像二点，取极限给接线值。若 $T$ 在缓冲内也有缺失，先恢复全部缺失的原格键来上盖**接线二点**。对有缺失的 $W$，只在仍有的站中镜像加边连接成树（这些新增边都在同侧，不影响折叠）；当仅余一站时无需加键，空集则无需估计。由 GKS 得到全格两盒接线的粗上盖 $C_K q(d)/q(r)$。

普通双无源试验中，$w$ 的完整分量碰 $W$ 的概率同理至多为 $m_W(w)^2$。此处揭开 $w$ 分量的未碰记录，补图配分比取平方，最后用普通双无源两点连通率等于二点平方。在任意原格子图上同样先接线再增域。

## 保留同一个外壳事件

取有限确定标点集 $P$ 在正侧，所有点距 $o$ 至少 $C_K r$，$d\ge 2Lr$。在原对称自由盒的折叠记录中，只保留 $A\cap P=\varnothing$，揭出碰 $P$ 的所有折叠分量之并 $U$。对应余图 $T=\Gamma-(U\cup\theta U)$ 的未揭部分仍是一份无源电流。若 $U$ 避开 $Q_{Lr}(o)$，则 (5) 控制后续命中；平均 $G_T(o,\theta o)$ 时可丢掉好记录的限制，总量正好为 $\Pr(o\in A, A\cap P=\varnothing)$。

坏记录的质量由[三种外配分比较](../../20261211-critical-magnetic-path/paper/reflection.tex)中 $h_U\le w_U$ 上盖于正半格普通双真空从 $P$ 碰缓冲盒的概率。缓冲盒由 $O_K(1)$ 个半径 $r$ 盒覆盖，逐个用普通接线平方及 (3)。无论给定哪份坏记录，其余图的后续命中仍有上一节的全格粗上盖。因此，耗尽后
$$
 \Pr(A\cap W\ne\varnothing, A\cap P=\varnothing)
 \le \frac{C_K}{q(r)}\Pr(o\in A,A\cap P=\varnothing)
  + C_K\frac{q(d)}{q(r)}\sum_{w\in P}\frac{q(|w-o|_\infty)^2}{q(r)} .   \tag{6}
$$
只须对固定有限的 $P$ 和 $W$ 取指示的弱极限，不需要构造无限孔域。

## 少访问盒的概率

取[原壳权](../../20261211-critical-magnetic-path/paper/annulus.tex) $Y_j(A,o)$，$r_j=R D^{-j}$，$d\asymp R$。取 $R$ 为充分大的二幂。若 $r_k\ge\max(r_{\min},C_K r)$，则对某些与 $K$ 无关的 $\alpha,c>0$，
$$
 \boxed{\Pr\left(A\cap W\ne\varnothing,\ \sum_{j=1}^k Y_j(A,o)<\alpha k\right)
            \le C_K\frac{q(R)}{q(r)} e^{-ck}.}                       \tag{7}
$$
只用前 $m=\lfloor k/2\rfloor$ 枚壳的独立 Poisson 标点，强度为相应 $W_j^o$。平均 (6)。首项由 t13d 的单站条件指数矩至多为 $C_K q(R)e^{-c_0m}/q(r)$。末项的求和因子均值至多
$$
                C\sum_{j\le m} q(r_j)/q(r)\lesssim r/r_m\le D^{m-k},
$$
因为每壳标点数均值至多 $C/q(r_j)$。用 $e^{\alpha k}$ 乘回避免概率并取足够小固定 $\alpha$ 即得。小 $k$ 由粗上盖处理。固定的深度范围及原壳距 $D$ 对所有 $K$ 相同。
