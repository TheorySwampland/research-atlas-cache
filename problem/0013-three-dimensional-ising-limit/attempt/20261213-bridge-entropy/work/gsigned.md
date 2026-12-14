# 有挫折时的实场差与图样赔率

这篇是独立的有限图推导。动机来自 [Ding–Song–Sun 第 2 节](https://arxiv.org/pdf/2107.09243#page=5) 的双归纳。原证明对两个条件斜率用到了铁磁 FKG。这里比较对象改为逐边取绝对值的铁磁图，并且允许选择两次钉扎的方向。以下不使用三维、平移不变性或极限假设。没有作优先权判断。

## 1　任意实键

有限图用权 $\exp(\sum J_{ij}\sigma_i\sigma_j+\sum b_i\sigma_i)$，实键和实场都可正可负。$m_o(J,b)$ 表单站磁化。令 $K_{ij}\ge |J_{ij}|$、$h_i\ge|a_i|$。则
$$
 \boxed{\quad
 \left|m_o(J,g+a)-m_o(J,g-a)\right|\le 2m_o(K,h).
 \quad}                                                            \tag{1}
$$
特别在任意共同场中，两站截断二点绝对值不超过 $K$ 零场的二点，取单站方向导数即可。硬钉扎可取极限。

### 一个标量计算

给定 $A,B\ge0$，置
$$
 M(s)=\sup_y\{A\tanh(y+s)-B\tanh(y-s)\},\qquad D(s)=A+B-M(s).
$$
$M$ 非减，$D$ 在 $s\le0$ 恒为 $2\min(A,B)$。在 $s\ge0$，$D(s)/(1-\tanh s)$ 非减。确实令 $t=e^{2s}$，$u=e^{2y}$，则
$$
   D(s)=\inf_{u>0}2\left(\frac A{1+tu}+\frac{Bu}{u+t}\right).
$$
零系数时结论直接。两系数都正，内部极小仅在 $t>\max(\sqrt{A/B},\sqrt{B/A})$ 时出现，此时 $\sqrt B(1+tu)=\sqrt A(u+t)$，代入得
$$
   \frac{D(s)}{1-\tanh s}
       =2\sqrt{AB}-\frac{(\sqrt A-\sqrt B)^2}{t-1}.
$$
其它情形取端点，比值为 $(1+t)\min(A,B)$，在阈值连续。故只要 $w\le z$、$z\ge0$、$k\ge0$、$b\le k$，
$$
 \begin{split}
 M(w+b)&\le\lambda M(w)+(1-\lambda)(A+B),\\
 \lambda&=\frac{1-\tanh(z+k)}{1-\tanh z}
           =\frac{1-\tanh k}{1+\tanh z\,\tanh k}.                    \tag{2}
 \end{split}
$$
先增 $b$ 到 $k$。$w\ge0$ 时用刚证的单调性和末式随 $z$ 非增。$w<0$ 时 $M(w)=M(0)$，左边可增到 $M(k)$。

### 双归纳

按 $(|V|,|\operatorname{supp} h|)$ 字典序。若 $h$ 只可能在 $o$ 非零，消去其它站后用 $\tanh$ 的区间增量在居中时最大即得。余下选 $v\ne o$ 使 $k=h_v>0$。记 $h^0$ 为抹去 $v$ 上 $h$ 之表。取
$$
  \tanh z=m_v(K,h^0),\qquad
  B_0=2m_o(K,h^0),\qquad
  B_\infty=2m_o(K_{\setminus v},(h_i+K_{iv})_{i\ne v}).
$$
$v$ 的铁磁有效场从 $z\ge0$ 变为 $z+k$。条件于 $v$ 后 $o$ 的均值不依赖 $v$ 的场，故按 (2) 的 $\lambda$ 有**恒等式**
$$
             2m_o(K,h)=\lambda B_0+(1-\lambda)B_\infty .            \tag{3}
$$
同时 $B_\infty\ge B_0$。

在有号图上暂去掉 $v$ 的全部单站场。两背景 $g\pm a$ 在 $v$ 的有效场写作 $x_+,x_-$，设 $w=(x_+-x_-)/2$。给 $v$ 同加 $-(x_++x_-)/2$，由少一个非零 $h$ 的归纳式在站 $v$ 应用 (1)，得 $|\tanh w|\le\tanh z$，即 $|w|\le z$。

条件于 $\sigma_v=\tau$ 后两背景的 $o$ 磁化分别写成 $r_\pm+c_\pm\tau$。要上盖的有向差为
$$
    r_+-r_-+c_+\tanh(y+w+a_v)-c_-\tanh(y-w-a_v),
          \qquad y=g_v+(x_++x_-)/2 .
$$
若 $c_+,c_-$ 异号或至少一个为零，同时令两个 $\tau$ 取同一符号即可使最后两项达线性上盖。这是给 $v$ 加同一无穷场的极限，由少一个非零 $h$ 的归纳至多 $B_0$（含常数项）。

若两斜率严格同号，必要时仅在有号图上把 $v$ 翻号，连同其键和单站场一起换元。这样 $A=c_+,B=c_-$ 都正，仍有 $|w|\le z,\ |a_v|\le k$。由 (2)，总差至多
$$
     \lambda(r_+-r_-+M(w))+(1-\lambda)(r_+-r_-+A+B).
$$
第一括号逐个共同场用归纳再取上确界，至多 $B_0$。第二括号是分别钉 $+1,-1$ 的差，删 $v$ 后变化场为 $a_i+J_{iv}$，绝对值至多 $h_i+K_{iv}$。用少一站的归纳至多 $B_\infty$。由 (3) 完成。交换两背景处理反向差。证明完毕。

## 2　带共同冻结的任意图样

令 $U,V$ 是两组不交站，$p$ 是其联合表。其它站可预先有任意共同冻结，先删去并计入实场。以 $K$ 零场图分别收缩 $U,V$ 为单站，记二点为 $d$。则
$$
  \left|\log\frac{p(a,b)p(a',b')}{p(a,b')p(a',b)}\right|
           \le 4\operatorname{arctanh}d,\qquad
  \left|\log\frac{p(a,b)}{p_U(a)p_V(b)}\right|
           \le 4\operatorname{arctanh}d .                           \tag{4}
$$
证明先删两对图样中各自不变的站，产生共同场。在变化站上，两种图样恰为相反。以 $a,b$ 的符号分别把变化站收成有号端点 $S,T$，删自环。其四项正比于原四项。固定 $T=\pm1$，给 $S$ 另加一共同场，使其两种条件有效场相反。于是条件磁化差的绝对值为 $2\tanh(|\log\mathrm{OR}|/4)$。用 (1)，比较端由 $K$ 的各原边相加，单站变场上盖为通往 $T$ 的 $K$ 键之和，故右端为两端铁磁二点的两倍。补回不变站再扩大两端，GKS 只增该二点。若有一侧不变则交叉比一。对 $a',b'$ 求和得第二式。

特别在三维原格 $|J|\le\beta_c$，从此处起使用[临界接线界][p]候选。小片直径 $r$，对侧距离 $L\gg r$，(4) 两个左端均至多 $C(r/L)^\alpha$，$\alpha>1/2$。若两侧直径至多 $M L$，分一侧为 $O((1+M)^3)$ 个充分小的片，改变图样时其它片固定，按对数交叉比相加即可。球面或固定 Lipschitz 曲面可用 $O((1+M)^2)$ 片。无限图的柱记录由有限图传递，再以单调类扩充。故对有号图也有统一的正距双向密度比，不需任何局部去号假设。此处是一次臂上盖，[偶换图](ggap.md)的平方仍有独立用途。

[p]: ../../20261213-single-source-dynamics/work/seam.md
