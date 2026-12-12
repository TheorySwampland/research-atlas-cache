# 有孔自由域中一枚正钉盒与一张远壁

ising-c4-01 · Lacia。固定原题三维最近邻单位耦合、精确临界、无本底场。下列估计成立，使用 t13s [全尺度平方泡的直接推论](../../20261211-tangent-uniqueness/higher/bootstrap.md#直接推论)及[一枚接线盒 (3)](../../20261211-tangent-uniqueness/core/hit.md#接线与单端)，两稿 SHA-256 前缀分别为 ae5b86ef198e 与 9ea99b42ff03。对应主稿公式是[全尺度定理 eq:arms](../../20261211-tangent-uniqueness/paper/statement.tex)与[一枚接线盒 eq:onefull](../../20261211-tangent-uniqueness/paper/hit.tex)。上游为候选，本页核对应用，不重证全尺度定理。无需额外调用有号投影、相对余项或容量公式。

令 $Q_r(o)$ 为最大范数半宽 $r$ 格盒，$q(r)=G(0,\lfloor r\rfloor e_1)$，$g(r)=\sqrt{q(r)}$，$r\ge1$。有限域 $U$ 只用原格边，允许不连通、任意删点删边。$W$ 在 $U$ 外，令 $m_U^W(x)$ 为沿 $U$ 到 $W$ 的相邻键施加全正边界后 $x\in U$ 的磁化，其余边界自由。具体指数中的场是 $\beta_c$ 乘 $x$ 的已保留钉正邻居数。允许少用正边、降低这些非负键强，常数不依赖 $U,W$ 的复杂度。

* 若 $\operatorname{dist}_\infty(x,W)\ge r$，则
$$
                    0\le m_U^W(x)\le C g(r).                        \tag{1}
$$
    $W$ 可为任意远壁，不要求封闭。
* 若 $W\subset Q_r(o)$ 且 $d=|x-o|_\infty\ge3r$，则
$$
                    0\le m_U^W(x)\le C\,g(d)^2/g(r).                 \tag{2}
$$
    原题用边长 $r$ 的小盒时，取覆盖它的半宽 $r$ 格盒即可。原中心非格点、距离改欧氏范数时，远段只需改常数，近段用 $x$ 到实际钉盒距离至少 $cr$。有限个小半径可由定倍比较或取整处理。

## 增域和远壁

把 $W$ 中的参与站接成一枚自由点 $a$，保留所有到 $U$ 的重边，得到零场铁磁图。条件于 $\sigma_a=+1$ 再用全局翻号，精确有 $m_U^W(x)=\langle\sigma_a\sigma_x\rangle$。由 GKS，增添缺失格点和原格边、恢复正键强都只会增大这个二点。于是可先补成完整大自由盒，再令其自由耗尽，得
$$
  m_U^W(x)\le m_W(x)=E_\mu[\sigma_x\mid \sigma_W\equiv+1].
$$
只需钉住与 $U$ 相邻的有限集合。若扩大钉集，可用 FKG 单调性或再加无限强接线。这里的比较不需要 $U$ 在 $W$ 附近含有完整缓冲，亦不要求 $x$ 周围没有自由孔。

证明 (1) 时，取 $k=\lfloor r/2\rfloor$，$r\ge2$。补齐以后，在 $\partial Q_k(x)$ 的内顶点边界给定自旋。内部最近邻条件律与外部无关，再将给定边界换成全正作上盖。因此 $m_W(x)\le a_k^+$。由全尺度正臂 $a_k^+\le C g(k)$ 及固定倍率比较得 (1)。$1\le r<2$ 用一作上盖。只有外壁为正时这已给所求结论。

## 单盒远端

由上段增域和扩大钉集，$m_U^W(x)\le m_{Q_r(o)}(x)$。t13s 一枚接线盒 (3) 的前提为 $a_r^+\le K g(r)$，其结论在 $d\ge2Lr$ 成立，$L$ 只依赖 $K$。全尺度正臂让 $K,L$ 同时适用于全部半径，故这一段直接得 (2)。在 $3r\le d<2Lr$，实际钉盒离 $x$ 至少 $2r$。用 (1) 得 $C g(r)$，而 $g(d)\gtrsim_L g(r)$，也得到 (2)。

核对接线盒公式的吸收步骤时，在补齐后才调用[多壳预算](../../20261211-tangent-uniqueness/scale/shell.md)，取 $16r\le s\lesssim r$ 的壳 $F$ 使 $\max_F m_{Q_r(o)}\le\epsilon g(s)$。收缩正盒为自由点后的零场二点记 $Q$，壳内各对由原格下盖及 GKS 满足 $Q(i,j)\ge c q(s)$，$c$ 与 $\epsilon$ 无关。按[分隔式 (5)](../../20261211-tangent-uniqueness/core/barrier.md#只用线性响应的形式)，写 $m=m_{Q_r(o)}$，
$$
 m(x)\le \frac{2\epsilon}{c g(s)}\max_{i\in F}Q(i,x)
       \le \frac{2\epsilon}{c g(s)}\max_{i\in F}G(i,x)
                         +\frac{2\epsilon^2}c m(x).
$$
第二步条件于收缩点为正，GHS 将截断二点上盖于去场删盒图二点，再由 GKS 恢复原格。可先在充分大的自由盒作估计后送极限。固定 $\epsilon$ 很小吸收末项，随后固定 $L$ 使 $s\le Lr$，用 $g(s)\asymp_L g(r)$ 和 $\max_F G(i,x)\lesssim q(d)$ 即得所引式。单独引用有号首项的绝对余量而不再处理远端单站，会少一条 $g(d)$，直接用接线盒更方便。

## 同时使用两壁

若额外有一张远壁 $V$，令 $D=\operatorname{dist}_\infty(x,V)\ge1$。在同一个 $U$ 上把两组非负场相加，由 GHS 对一组场从零到目标积分，
$$
  m_U^{W\cup V}(x)\le m_U^W(x)+m_U^V(x)
            \le C\bigl[g(d)^2/g(r)+g(D)\bigr],\qquad d\ge3r .
$$
这里第一项对应小盒，第二项对应远壁，未移除任一自由孔。若固定邻居为任意符号，或在各已用外边上取值于 $[-1,1]$，由 FKG 夹在全负和全正之间，同式上盖磁化绝对值。允许任意额外正场靠近 $x$ 则不能使用单独小盒或单独远壁的上盖。

## 任意位置窗的积分

设 $U\subset Q_r(o)^c$，$1\le r\le R$。取任意格窗 $w$ 满足 $\|w\|_\infty\le1$、$\|w\|_1\le A R^3$，无需紧支或以 $o$ 为心。用全尺度幂 $g(s)/g(t)\lesssim (t/s)^\beta$ 于 $1\le s\le t$，其中 $\beta<3/4$。对任意 $1\le p<1/\beta$ 有
$$
        \sum_{x\in U}|w_x|\,m_U^W(x)^p
             \lesssim_{A,p} R^3 [g(R)^2/g(r)]^p.                    \tag{3}
$$
特别是 $p=1$ 除以高斯磁单位 $a_R\asymp R^3g(R)$ 得 $C_Ag(R)/g(r)$。

证明时，在 $r<d<3r$ 按离盒壁的距离 $j=d-r$ 分层，用 (1)，总共至多
$$
       C r^2\sum_{1\le j\le2r}g(j)^p\lesssim_p r^3 g(r)^p.
$$
由于 $2p\beta<3$，此量满足 (3)。在 $3r\le d\le R$ 用 (2)，二幂分层求和，费用为
$$
   \frac{C}{g(r)^p}\sum_{2^j\lesssim R} 2^{3j}g(2^j)^{2p}
        \lesssim_p R^3 g(R)^{2p}/g(r)^p .
$$
最后 $d\ge\max(R,3r)$ 直接用 (2) 与窗的一次范数。整数端点的重计可以保留。若 $U$ 仅与 $W$ 不交而允许深入 $Q_r(o)$，近壁的分层不再自动成立，(3) 使用了外域假设。

## 有号边界下的复指数

给定任意有限零场铁磁图，令 $H\ge0$ 为一枚边界产生的全正场，也可以是任意非负场。写 $E_h$ 为实场 $h$ 下期望，$m_i(H)=E_H\sigma_i$。给定实向量 $f$，置
$$
       Y=\sum_i f_i\sigma_i,\qquad M=\sum_i |f_i|m_i(H),\qquad
       V=E_0\left(\sum_i |f_i|\sigma_i\right)^2 .
$$
对任意两组 $-H\le h,h'\le H$、任意 $z\in\mathbb C$，令 $a=|\Re z|$，有
$$
   \boxed{\quad
     |E_h e^{zY}-E_{h'}e^{zY}|
         \le C |z| M\exp(9a^2 V/2+3a M).
   \quad}                                                           \tag{4}
$$
在纯虚轴可直接取 $C=2$，无高频指数损失。

先对正窗 $g$ 记 $G=\sum_i g_i\sigma_i$，$M_g=E_HG$，$V_g=E_0 G^2$。由[正负场比较 (4)](../../20261211-tangent-uniqueness/core/surface.md#对称面上的极小化只需一枚剂量)及翻号，对任意 $s\ge0$，
$$
  0\le E_{H+sg}G-E_{-H+sg}G
        = E_{H+sg}G+E_{H-sg}G\le2M_g .
$$
从 $0$ 积到 $a$，两份对数矩母函数差在 $[0,2aM_g]$ 内。GHS 对非负场给 $E_H e^{aG}\le\exp(aM_g+a^2V_g/2)$，故
$$
  0\le E_H e^{aG}-E_{-H}e^{aG}\le 2a M_g \exp(aM_g+a^2 V_g/2).
$$

取 $g_\pm=2|f|\pm f$，逐点 $|f|\le g_\pm\le3|f|$，故 $M_{g_\pm}\le3M$、$V_{g_\pm}\le9V$。对任意 $v\in[-1,1]^U$ 有 $\max_\pm|g_\pm\cdot v|\ge|f\cdot v|$。当 $a>0$ 时，令
$$
   D(v)=\frac{|z|}{a}\sum_{g=g_\pm}
                      (e^{a g\cdot v}-e^{-a g\cdot v}).
$$
于是 $\partial_iD(v)\ge|\partial_i e^{z f\cdot v}|$。对任意 $v\ge v'$ 沿线段积分，
$$
   |e^{z f\cdot v}-e^{z f\cdot v'}|\le D(v)-D(v').
$$
共有序耦合可由相同随机更新的单站热浴、相同初态并取平衡极限实现，令 $\sigma_{-H}\le\sigma_h,\sigma_{h'}\le\sigma_H$。不需 $\sigma_h,\sigma_{h'}$ 之间有序。分别与 $\sigma_{-H}$ 比较，取期望可用 $2(E_HD-E_{-H}D)$ 上盖。代入正窗式与翻号关系即得 (4)。当 $a=0$，直接用
$$
  |e^{z f\cdot\sigma_h}-e^{z f\cdot\sigma_{h'}}|
       \le |z|\sum_i |f_i|(\sigma_{H,i}-\sigma_{-H,i})
$$
取期望即可。

对 (3) 的几何，$f=w/a_R$ 时 $V\lesssim_A1$，由二点行和、$|w|$ 的一次范数和 GKS 恢复原格得到。$M\lesssim_A g(R)/g(r)$。故在任意固定竖带上 (4) 的上盖为 $C_A(1+|z|)g(R)/g(r)$，常数也依赖带宽。各预定有限阶复导数在略小竖带上同样成立。边界影响可先逐图样上盖再任意混合。若比较的自由图本身也改变，需要再单独处理那一步。
