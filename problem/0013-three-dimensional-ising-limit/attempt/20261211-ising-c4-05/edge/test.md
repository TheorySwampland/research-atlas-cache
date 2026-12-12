# 浅柱稠密处的极值检验

**条件证明。** 采用[有限板 (1)–(5)](slab.md)、[近平片的正负薄层](../stationary/insert.md)、[周期值](../stationary/period.md)及其输入。只在全图最浅层检验。相对于[稠密短柱](../stationary/net.md)，结论的误差不含周期与局部半径之比。为保留体积罚项，两向改动都只使用指定深度以内的列，不要求密网中每一列都浅。

## 结论

按[体积惩罚 (1)](../stationary/penalty.md)取常权，写
$$
    \mathcal F(h)= b_{P,a}(h)-\lambda b_{P,b}(h)
                    -(1-\lambda)c_0\sum_{D_P} h_i ,
                       \qquad 0<\lambda\le1 .
$$
允许两倍率取子列极限。$D_P$ 在求和号下指完整周期胞。设 $\min h=0$，$P\ge4r$，在原点半宽 $r$ 的方片内每点距某个深度不超过 $d$ 的列至多 $d$。取
$$
   u=d/r\longrightarrow0,\quad d\ge1,\qquad
   l=o(r),\qquad \sqrt u\,r^3=o(l^3).
$$
例如 $l=\lceil r u^{1/8}\rceil$。对所有下文局部改动，假定 $\mathcal F$ 的增益至多 $o(l^3)$。极大图自动满足，允许有号试探深度，因为同一常数移回不改目标。

取 $0\le v\le l$，支撑在原点半宽 $l$ 的方片，离散 Lipschitz 条件 $|v_i-v_j|\le C(1+|i-j|_\infty)$。令 $V(v)=c_0\sum v_i$，$B_a$ 为有限图样的负洞容量，归一已除以 $a^3$。则
$$
 \boxed{\quad B_a(v)-\lambda B_b(v)-(1-\lambda)V(v)\le o(l^3).\quad} \tag{1}
$$
误差在固定 Lipschitz 上盖内一致。$a,b$ 可任意，且不限制 $P/r$。若 $\lambda=1$，容许无穷深度列。

## 加深检验

先在一张格上证明。暂用 $D$ 表原图的正钉集合，$\widehat D$、$A_D$、$s$、$B_j$、$L$ 沿用[有限板](slab.md)。设
$$
                     D_v\quad\text{是深度}\quad h\vee v
                              \quad\text{的正钉集合}.
$$
则
$$
  H_{D_v}(D\setminus D_v)
      = A_D\left[B(v)+O\left((l/r)^\gamma l^3+\sqrt u\, r^3\right)+o(l^3)\right].
                                                                      \tag{2}
$$

先从 $D_v$ 补成 $D_v'$。在 $B_3$ 只补深度 $v_i+s$ 至 $L$ 的有限板，在 $B_2\setminus B_1$ 再补齐深度零到 $s$。第一步每个待补点周围半径 $c s$ 内仍有[有限板](slab.md)所需的正线段。确实，距待补点水平 $c s$ 内任一点，原密网在它的 $d$ 邻域中有一列 $k$，$h_k\le d$，$v_k\le v_i+C(1+c s+d)$。取 $c$ 足够小，网柱在改动后仍延伸到所用深度并向下持续。故第一步的分胞屏蔽费用仍成立。第二步离 $v$ 的支撑至少固定倍 $r$，故仍有完整的局部平壁。$D_v$ 包含 $D$ 下移 $l$ 格后的集合，所以按有限板 (1)–(3)，总费用至多 $C\sqrt u\, A_D r^3$。

记 $\widehat D[-w]$ 为在新平壁的局部把壁向下移 $w$，只放开深度小于 $w$ 的站。逐列有
$$
      \widehat D[-v-s\mathbf1_{B_1}]
                       \subseteq D_v'\subseteq \widehat D[-v].
$$
对左端先将 $B_1$ 的平壁降低 $s$，得低面 $D^{\rm low}=\widehat D[-s\mathbf1_{B_1}]$。令 $A'=\chi_{D^{\rm low}}(\sigma_{v_{1-s}})$。在低面上继续加深 $v$ 的费用由[局部平壁 (2)](flat.md)对[开洞权](../obstacle/pair.md)给出，为 $A' B(v)[1+O((l/r)^\gamma)]$。同样，右端直接从 $\widehat D$ 加深的费用为 $A_D B(v)[1+O((l/r)^\gamma)]$。

为比较两个根系数，取 $c_*=1/8$，取 $t_0$ 为小固定数，$t_0<c_*/20$。设 $Z$ 为高度 $\lfloor t_0 r\rfloor$ 处磁点的清洁小盒预测。把从低面补到高面的 $s$ 层薄板切成边长至多 $s$ 的格胞。若低面外侧缺少完整的正半空间，则在低面深度 $s$ 处仍有整片 $B_2$ 的局部正板，$B_2\setminus B_1$ 保留的较高站只为额外正钉。故各胞的预测用小固定倍 $t_0r$ 的缓冲，归一预测与一之差的总和为 $O_{t_0}(s/r)$。这也让从低面补至 $\widehat D$ 的总容量费用至多 $C_{t_0}(s/r)W_D(r)$，取一固定 $t_0$ 即可。对上述 $Z$，[有限板 (2)](slab.md)的总误差至多 $C_{t_0}(s/r)g_{t_0 r} W_D(r)$。这里中间集合都包含 $D$ 向下平移 $s$ 格后的集合，因 $D$ 向下封闭。于是局部平壁 (2)、有限板 (3) 与两个平壁高度 $t_0 r,t_0 r+s$ 的配对比较给
$$
             A'/A_D=1+O((t_0/c_*)^\gamma)+o_{t_0}(1).
$$
先送格与尺度比极限再送 $t_0\to0$ 得 $A'/A_D\to1$。

由于 $B(v)\le C l^3$，结合上述夹逼及两次补板费用，得到 (2)。这里只比较总值，不用是否存在板下空腔来改变可测图样。

## 只抬浅列的正向检验

在半宽 $O(l)$ 的区域内选边长 $m\asymp l$ 的方片 $Q$。固定 $0<\rho<1$，令 $t=\lfloor\rho m\rfloor$。将 $Q$ 中所有 $h_i\le l$ 的列改为深度 $-t$，其它列不改，所得正钉集合为 $D^{+}$。则
$$
          H_D(D^{+}\setminus D)
                   = A_D\big[C(t\mathbf1_Q;0)+o(l^3)\big].          \tag{3}
$$
上盖把 $\widehat D$ 与整片正柱一起补满。费用由有限板 (3)、局部平壁 (2) 得到。下盖先在 $D^{+}$ 中补成 $\widehat D\cup D^{+}$，费用由 GHS 不超过原来补板费用。再只在 $Q$ 内缩 $s$ 后的方片上将高度从一补至 $t-s$。当前 $h\le d$ 的网柱都已升到 $t$，所以每个待补点周围半径 $c s$ 的环带都有 $d$ 邻域内长 $d$ 的正线段，在零层以下同样成立。用有限板第一步的整盒屏蔽和 (1)，费用仍为 $O(\sqrt u A_D r^3)$。由单调性至少补成了 $\widehat D$ 和内缩的正柱。内缩与降低改变的平壁容量至多 $C s l^2$，常数可依赖 $m/l,\rho$。宽度增量不增，比较外扩与原值；高度增量不减，以上升至两倍的总值作割线上盖。两者都用[柱并 (3)](../hull.md)。这证明 (3)。

## 周期和罚项

在倍率 $a$ 的细表，尺度改为 $ar$、$al$，网距可取 $C ad$。模板跨越一个粗格边界时可能有 $O(a)$ 的跳变，因此上文 $v_k\le v_i+C(1+c s+d)$ 中的一格换为 $a$ 格，仍小于所留余量。方片按整胞铺开。上述证明取 $s$ 为细表的 $\lceil\sqrt{(C ad)(ar)}\rceil$。在其它周期副本已作部分同类变动时，全图高度差至多 $C l$ 个粗格，故[有限板 (5)](slab.md)使单个副本的 $A_D$ 可统一换成最初的值，带相对 $o(1)$。对全部副本依次作改动再取每胞平均，按[周期稿 (1)](../stationary/period.md)之前的论证得单胞版 (2)、(3)。倍率 $b$ 同理。取无穷深度时先用共同截断后按周期稿 (4) 送极限。若按倍率取子列极限，可先以足够接近的有限倍率对下文有限份测试作同一计算。

将两份标定记为 $A_a,A_b$，令 $\delta=1-\lambda$，$D_*=A_a-\lambda A_b$，$N=A_a+\lambda A_b$。二者 $A_a,A_b\ge1$。负向改动的体积代价为 $c_0\sum_i (v_i-h_i)_+$，故 (2) 与最优性给
$$
 A_a B_a(v)-\lambda A_b B_b(v)
            \le \delta c_0\sum_{h_i\le l} v_i+o(N l^3).             \tag{4}
$$
先只用 $v=t\mathbf1_Q$ 检验负向，需避免它在边缘的跳变。改取边长 $m$ 的方片上高度 $t$，周围宽 $\sqrt\rho\,m$ 的带中线性降至零，离散取整。用[薄层 (3)](../stationary/insert.md)及单调性夹在内外两薄片之间。先取尺度极限再 $\rho\downarrow0$，得 $D_*\le\delta+o(N)$。

正向改动节省体积至少 $c_0 t \#\{i\in Q:h_i\le l\}$。用 (3) 与薄层 (3) 同理得到对各个固定比例方片
$$
       \delta\,\#\{i\in Q:h_i\le l\}\le D_* |Q|+o(Nl^2).              \tag{5}
$$
这里 $m/l$ 为固定小正数，$t=\lfloor \rho m\rfloor$。先送尺度极限后 $\rho\downarrow0$，所以 (5) 的小量可在任意固定有限份方片上同时使用。特别 $D_*\ge-o(N)$，配合上界与 $A_a\ge1$ 得 $N\le C A_a$。

在支撑片上用细度 $\epsilon l$ 的格方片逼近 $v$。按 (5) 乘各片的非负高度上确界再求和，逼近误差至多 $CN(\epsilon+1/l)l^3$。最后送 $\epsilon\to0$，得
$$
       \delta c_0 \sum_{h_i\le l}v_i
                      \le D_* V(v)+o(A_a l^3).
$$
将它代入 (4)，除以 $A_a$ 后有
$$
       B_a(v)-\theta B_b(v)-(1-\theta)V(v)\le o(l^3),
             \qquad \theta=\lambda A_b/A_a=1-D_*/A_a .
$$
而 $\theta\ge1-\delta/A_a-o(1)\ge\lambda-o(1)$，且 $V(v)\ge B_b(v)$，故得 (1)。

这里未证明最浅位置的稠密性。若在每个允许的 $l$ 上都有一个固定正差额的 Lipschitz 模板，则最大图不能在相应的最浅位置形成细密浅柱网，见后续的[浅端计数](peak.md)。
