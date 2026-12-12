# 用实际行和控制混合一次式

ising-01 · Lacia。与 ising-max-09 讨论后的候选。采用[删根 (3)](../covariance/incidence.md)和 09 [全矩 (1)–(2)][moment]。先按每行的真实大小分档，再只从小行向大行计算。相加后无需用最大行和。依赖的是含 $\Delta_i^2$ 的全矩，只有实际命中数的尾界不能直接替代它。

## 方向估计

有限连通零场二体铁磁图，非负角表 $u$ 在首根前。对非负非零的参考标 $y$、方向 $w$、测试 $f$ 记
$$
  q_i=-D_i\log M(u),\quad \Gamma_{ij}=D_jq_i,\quad
  p_i=\Gamma_{yi},\quad r_i=\Gamma_{if},\quad
  q_f=\sum_i f_i q_i,\qquad \dot{}=D_w .
$$
所有方向固定，$\dot p_i,\dot\Gamma_{ij}\ge0$。$n$ 为 $f$ 正支撑上 $p_i$ 所占的二幂档数。对每个 $0<\epsilon\le1/2$，
$$
 \boxed{\quad
   \dot\Gamma_{ff}\le
      C n\,\log^4(2/\epsilon)
                   \sum_j f_j r_j\,\dot p_j/p_j
               +\epsilon q_f\dot q_f .
 \quad}                                                           \tag{1}
$$
$C$ 为绝对常数。$n$ 也可换成 $C[1+\log(\max p_i/\min p_i)]$，只取支撑上。特别若所有 $p_i$ 在同一固定倍率内，这里没有随站数或 $r_i$ 振荡增加的损失。

## 单站恒等式

取端点 $y,w$ 的重权双流带端根，$c=\Gamma_{yw}$。设 $K$ 是带端分量，$D$ 是余图，$\Delta_i=q_i-q_i^D$，$X_i=\mathbf1_{i\in K}+\Delta_i^2$，按重权概率取 $E_*$。由[删根前两矩](../covariance/incidence.md#删根与虚三阶导数)，
$$
       c E_* X_i=p_i\dot q_i,\qquad
             2c E_*\Delta_j=\dot p_j .
$$
对第一式沿 $j$ 取导，保留未归一权，其导数是乘 $2\Delta_j$。得
$$
  \frac{p_i\dot\Gamma_{ij}+\dot q_i D_j p_i}{2c}
       =E_*\big[X_i\Delta_j+\Delta_i(\Gamma_{ij}-\Gamma_{ij}^D)\big].
                                                                    \tag{2}
$$
这里 $i,j$ 可相同。$D_j p_i\ge0$，故
$$
   \dot\Gamma_{ij}\le
        (2c/p_i)E_* X_i\Delta_j+\Gamma_{ij}\dot p_i/p_i .         \tag{3}
$$
第二项在全体有序对上乘 $f_i f_j$ 正好给 (1) 的和。

## 有序计算

把 $i$ 按 $r_i/p_i\in[2^l,2^{l+1})$ 和 $p_i\in[2^k,2^{k+1})$ 分为 $S_{lk}$。在 $\dot\Gamma_{ff}$ 中按对称性只计算 $i$ 的 $l$ 不大于 $j$ 的 $l$ 的部分，然后至多乘二。对一档取
$$
  X_{lk}=\sum_{i\in S_{lk}}(f_i/p_i)X_i,\qquad
                         F_{lk}=f\mathbf1_{S_{lk}} .
$$
应用 09 [全矩 (2)][moment]，在这张表的支撑上有
$$
    L_{lk}=\sup_i\sum_{a\in S_{lk}}
                     \Gamma_{ia}f_a/p_a\le 4\cdot2^l,\qquad
    B_{lk}=\sup_i p_i\,\Gamma_{w,F_{lk}/p}/c
                  \le 2\dot q_{F_{lk}}/c .
$$
取 $D=C_1\log^4(2/\epsilon)$，$C_1$ 充分大，
$$
       E_* X_{lk}\mathbf1_{\{X_{lk}>D2^l\}}
                     \le (\epsilon/4)\,\dot q_{F_{lk}}/c .
$$
确实 $(D/\log^2(2+D))^{1/3}$ 可由任意常数倍 $\log(2/\epsilon)$ 从下控制，只需增大 $C_1$。在 (3) 第一项的这部分，所有 $j$ 只用 $\Delta_j\le q_j$。对 $l,k$ 相加并收回前因子，总费用至多 $\epsilon q_f\dot q_f$。这里不以每档都支付全部 $\dot q_f$。

其余部分给定 $j$，对每个 $k$ 有
$$
       \sum_{l\le l(j)} D\,2^l\le 2D\,r_j/p_j .
$$
乘 $f_j$ 及 $2c E_*\Delta_j=\dot p_j$，计入 $k$ 和半面对称性即得 (1)。这一环节使用实际行和本身，从而在 $\Gamma_{ff}\ll q_f^2$ 时也能计费。

## 只读两个时刻

在题定三维原格可把 $y$ 取远标，$p_i=D_iJ$。先自由耗尽，再以单站除以其到原点二点后送远，[远标传递 (2)–(3)][charge]保证各项导数收敛。用连续的对数比上盖 $n$。给一条分段光滑非减角路径，在一段 $[a,b]$ 上所有 $p_i$ 在每个时刻相差至多 $C_*$，令
$$
         \delta=\sup_{i:f_i>0}\log\frac{p_i(b)}{p_i(a)} .
$$
由 $r_i$ 随路径非减，(1) 积分得
$$
  \Gamma_{ff}(b)-\Gamma_{ff}(a)
    \le C_{*}' \delta\log^4(2/\epsilon)\,\Gamma_{ff}(b)
                  +\tfrac12\epsilon\,[q_f(b)^2-q_f(a)^2].           \tag{4}
$$
因此 $\delta$ 足够小时有
$$
  \boxed{\quad
    \Gamma_{ff}(b)
      \le 2\Gamma_{ff}(a)+
          C\exp(-c\delta^{-1/4})[q_f(b)^2-q_f(a)^2] .
  \quad}                                                           \tag{5}
$$
依赖 $C_*$，若 $\delta=0$ 则取极限。若只预先规定两端的 $p_i$ 均在同一固定档，中间的常数由单调性自动保证。这里 $f$ 在整段须相同。

## 加权后有多少个谱方向

沿内窗 $v$ 的射线，$u=xv$，取 $0\le a<b$，终剂量仍在首根以前。按 05 [外块 (2)–(3)][second]，
$$
    \Gamma_{ff}(x)=\|E+X(x)\|_{\rm HS}^2,\quad
    X(x)=Q^* x(I-xD)^{-1}Q\succeq0,\quad
    \operatorname{tr}X(x)=q_f(x),\quad \|E\|_{\rm HS}^2=G_{ff}.
$$
这里 $D$ 是内窗自伴块，非零谱为正负倒根。记 $\beta_i$ 为按其一份特征基读取的 $X$ 输入权，即在 $D$ 的特征向量 $e_i$ 上取 $\beta_i=\|Q^*e_i\|^2$，$d_i$ 为对应有号倒根。在 $q_f(b)>0$ 时定义
$$
          \omega_i=\frac{b\beta_i}{(1-bd_i)q_f(b)} .
$$
这是概率分配。由 (5)，在其整段假设下，
$$
 \boxed{\quad
  \sum_i\omega_i^2\le
      C\frac{G_{ff}+q_f(a)^2}{q_f(b)^2}
                     + C\exp(-c\delta^{-1/4}) .\quad}              \tag{6}
$$
确实 $X(b)$ 是相应秩一正算子之和，其平方迹至少为各项平方迹之和。再用 $\|X(b)\|_{\rm HS}^2\le2\Gamma_{ff}(b)+2G_{ff}$ 及 $\Gamma_{ff}(a)\le G_{ff}+q_f(a)^2$ 即得。若有一组谱点承担至少 $\theta$ 的权，其数目至少为 $\theta^2$ 除以 (6) 右边。可在每个重根空间先对角化相应压缩再使用。本估计用的是外窗实际贡献，不是计入任意多枚不影响读数的根就能满足。要应用到一般移动试验，仍需找到能同时使 $\delta$ 及 (6) 第一项小的剂量区间。

[moment]: ../../20261211-ising-c4-09/row/moment.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[second]: ../../20261211-ising-c4-05/zero/second.md
