# 单位磁波在满权附近的必要质量

采用[重原子 (1)](heavy.md)和[固定内部向量 (1)–(2)](escape.md)及其逐切线候选前提。仍假设线段内部缺陷非零，且所用同号位置窗有 $A(d)\le C d^a$，$4\delta<a\le1$。记 $\delta=\beta-1/2,\ m(h)=\sqrt{hK_X(h)}$。这里改用原子权在一端的累积，而非[高横频 (1)](over.md)的强矩，因而可取临界指数
$$
                 p_*=\tfrac12+\tfrac a4,\qquad
                    t_h=(h^{a/2}m(h)^2)^{1/p_*}.
$$
$t_h\to0$，且 $t_h\le C h^{(a-4\delta)/(1+a/2)}$。

## 结论

取实偶 Schwartz 磁质量窗 $F$，其 Fourier 原像支在 $[-1,1]$，$F(0)=1$。在单位切线 $Y$ 定义
$$
      H_{Y,F}(t)=
          \big\|\mathbf1_{\{1-W_*\le t\}}J_Y F\big\|^2,
       \qquad W_*=\sup_x\mu_Y(\{x\}).
$$
用 $X^{[1/h]}$ 表长度单位换成 $h$ 的切线。存在固定 $C_0>0$ 使
$$
  \boxed{\qquad
          m(h)^2 H_{X^{[1/h]},F}(C_0 t_h)
                             \longrightarrow\infty .
  \qquad}                                                           \tag{1}
$$
这份量除以 $m(h)^2$ 后严格趋零，由[单磁强连续性和零长度排除](escape.md#一份固定内部向量)即得。取
$$
                   \kappa=\frac{2\delta(1+a/2)}{a-4\delta}.
$$
若在一列 $h\downarrow0$ 上，单位磁波在 $0<t<t_0$ 有共同上盖 $H_{X^{[1/h]},F}(t)\le C t^\kappa$，就与 (1) 冲突。因此在上述同号环带前提下，这样的上盖足以排除该切线的非零缺陷。特别 $a=1$ 时只需指数 $3\delta/(1-4\delta)$。这里未证明这份上盖。

## 先按距离分带，再取满权阈值

沿用[重原子稿](heavy.md#环带和重原子)的输出 $u_*$、固定盒 $Q$ 和两样本核 $P'_d$。有常数 $C_1$，当 $C_1 h^2\le t\le1$ 时，
$$
    \boxed{\quad
       \|\mathbf1_{\{Q,\ \Lambda'\le h,\ 1-W_*\ge t\}}u_*\|
                         \le C h^{a/2}m(h)t^{-p_*}.
      \quad}                                                        \tag{2}
$$
取 $D$ 为 $C_2 h/\sqrt t$ 与 $2C_2 h/\sqrt t$ 之间的二幂，先取固定 $C_2$ 充分大，再取 $C_1$ 使 $D\le1$。在所用输出上，两样本相距大于 $D$ 的概率至多 $2h^2/D^2\le t/4$，至少一份未由 $\theta$ 保留的费用至多 $C h^2\le t/4$。因为两样本互异的概率至少为 $1-W_*$，如[重原子稿末节](heavy.md#同时观察一列距离)，上述事件上必有
$$
                       \sum_{d\le D} P'_d\ge c t ,
$$
总和按正二幂。取充分小的固定 $\nu>0$ 使 $a/2-\delta-\nu(1+\delta)/2>0$。至少有一档 $P'_d\ge t_d=c' t (d/D)^\nu$，取 $c'$ 使全部阈值之和小于 $ct$。由 $D\sqrt t\asymp h$ 及滑动上幂，
$$
          m(d\sqrt{t_d})\le C m(h)(D/d)^{\delta(1+\nu/2)}.
$$
应用[重原子 (1)](heavy.md#环带和重原子)并对 $d$ 求和，得 (2) 左边至多
$$
     C m(h)t^{-1/2}D^{a/2}
          \sum_{d\le D}(d/D)^{a/2-\delta-\nu(1+\delta)/2}.
$$
代入 $D$ 即证 (2)。这一证明不要求不同距离带在谱上互斥。

## 回到磁向量

以固定外窗收缩，(2) 对[固定内部向量](escape.md#一份固定内部向量) $v$ 成立，删去 $Q$ 并将 $\Lambda'$ 换成内部 $\Lambda$。$V_h=J_X[F(hN)]$ 支在 $\Lambda\le h$，范数至多 $C_F m(h)$，且
$$
                         \langle V_h,v\rangle
                                  \longrightarrow \langle J1,v\rangle\ne0.
$$
取 $t=C_0 t_h$，显然 $t\ge C_1h^2$ 在小 $h$ 成立，因为 $m(h)$ 有正下界。用 (2) 得
$$
       |\langle V_h,\mathbf1_{\{1-W_*\ge C_0 t_h\}}v\rangle|
                                    \le C_F' C_0^{-p_*}.
$$
取 $C_0$ 充分大，使右侧小于非零极限模的四分之一。故以 $g(h)=\|\mathbf1_{\Lambda\le h}v\|$，有
$$
        0<c\le g(h)\,\|\mathbf1_{\{1-W_*\le C_0 t_h\}}V_h\|
             =g(h)\,m(h)\sqrt{H_{X^{[1/h]},F}(C_0t_h)} .
$$
按[零长度排除 (1)](../midpoint/exclude.md)，$g(h)\to0$。平方即得 (1)。整个证明无需将原子事件的锐投影作用到裸磁分布，也没有把不变平均的单次角分布代替逐切线的原子权分布。
