# 典型表在局部重采样下的稳定性

沿用[分层网格](net.md)、[先平均标签](marginal.md)的两层原格和正规面、体阵列，$T=Nq_R$、$p=2$ 或 $3$、$\xi=p-2b>0$。$T$ 为充分小的固定常数，$k\ge k_0$，$x=(\sigma_i,\tau_{ki})_{i\in S}$，$\mu$ 为这张双层符号表的边际，$Z=Z(x)$ 是和表。$J(x)$ 取[对数次幂稿](interval.md)的条件磁荷差，远根固定一枚，或取无穷远版本。这里给出带连续分数的充分条件，供没有空环带时使用。

## 结论

存在非负翻号偶函数 $V(x)$，只通过 $Z$ 依赖 $x$，以及固定 $\delta,c>0$，使
$$
 \begin{gathered}
      E_\mu V\le C e^{-c/T},\\
      V(x)\le\delta,\quad y\ge x
          \quad\Longrightarrow\quad
                   J(y)-J(x)\ge c\, C(A(x,y)).
 \end{gathered}                                                       \tag{1}
$$
其中 $A(x,y)$ 表任一层符号改变的位置集，若 $x\le y$，恰为和标签改变的位置集。

另取任一块 $P\subset S$，$|P|\le C_0 N 2^{-\alpha m}$，$m\ge0,\alpha>0$ 固定指数。令 $x'\sim\mu$ 在给定 $P$ 外资料后独立重抽 $P$，两份外部自旋相同。对某个 $\kappa>0$，任意预给的固定 $c_1>0$，有
$$
          \Pr\{|V(x)-V(x')|>c_1\,2^{-\kappa m}\}
                         \le C\exp[-c\,2^{\kappa m}/T] .            \tag{2}
$$
常数可依赖 $C_0,\alpha,c_1$。这是**对原边际和重抽共同平均**的上盖，未对任一固定外表逐一断言同一概率界。无需 $P$ 的空间直径有上盖。

## 同时支付所有转移

用[分层网格](net.md)构造的第 $n$ 层父子转移，包括远根和二站检验，$t_n=4R\,2^{-n}$。一次转移先把两个端点换成子盒代表，再给出新增报告。仅计后一步，设 $D_n(s)$ 为这些转移的最大向下变化，粗层图样 $s$，条件协方差均除以完整原格对应二点。对不存在转移的层定义为零。记
$$
  u_n=c_2 2^{-n\xi/4},\qquad
  f_n(s)=\min(1,(2D_n(s)/u_n-1)_+).
$$
$c_2$ 取网格稿的常数。每层只有先前确定的有限组网格转移。对包含六面完整盒的原格，最终转移后报告集合不再变化，所以每份有限表只有有限个非零 $f_n$。网格证明将每条转移的失败阈值减半，仍有
$$
      E f_n\le C e^{-c 2^{n\xi/2}/T},\qquad
      \max_i\|\Delta_i f_n\|_\infty
                   \le C 2^{n\xi/4}g_{1\vee t_n}.                 \tag{3}
$$
这里 $\Delta_i$ 表两号之差。为证后式，每份报告的给定站离两端至少 $t_{n+1}$。按[分层网格 (4)](net.md)使用 09 端三阶界，条件协方差比随一枚报告符号改变的振幅至多 $C g_{1\vee t_n}$，也可用[前段稳定性 (4)](interval.md)的单站版。取最大值后常数不随转移数增加。

固定 $l>2b$，令
$$
                V_n(x)=2^{nl}E[f_n(\sigma_S)\mid Z=Z(x)],
                       \qquad V(x)=\sum_n V_n(x).
$$
则 (3) 给出 (1) 的期望界，并且
$$
        \max_i\|\Delta_i V_n\|_\infty\le C g_R\,2^{n d},
                       \qquad d=l+\xi/4+b .                        \tag{4}
$$
确实，改一枚原始符号仅改变一枚和标签，给定和表后由[隐号耦合 (4)](hidden.md)及本身一站，粗层期望总变动数至多为常数，用 (3) 即得。翻号后各条件协方差不变，故 $V$ 偶。

若某个远根单站或某对近站的条件协方差比小于 $1/2$，其必要条件是某条相关转移的下降超过 $u_n$，此时 $f_n=1$。对于距离 $r$ 至 $2r$ 的站对，转移层满足 $2^n\ge c_3 R/r$。因此在给定 $Z$ 后，远根单站失败的总概率至多 $V$，而 $E_r^c$ 的条件概率至多 $C V(r/R)^l$。在[先平均标签 (2)](marginal.md)中，对 $A_{jr}$ 用 $C(A_{jr})\le C(A)$，再以 $N q_r\le C T (R/r)^{2b}$ 对二幂求和，得到 (1) 的比较。

## 重抽任一小块

取 $\theta>0$ 足够小，使 $2d\theta\le\alpha/4$。由 (4) 对 $n\le\theta m$ 求和，前段 $V^{(1)}$ 的每一站振幅至多为 $C g_R 2^{d\theta m}$。在指定块外自旋后，对实际块内条件律应用[缓冲区 (3)](buffer.md)的鞅论证。任意固定的外部符号不增大所用的二点影响上盖。因此
$$
   \Pr\{|V^{(1)}(x)-V^{(1)}(x')|>u\}
                  \le C\exp[-c u^2 2^{3\alpha m/4}/T] .
$$
其余 $V^{(2)}$ 对两份样本都有期望至多 $C e^{-c 2^{\theta m\xi/2}/T}$。选 $0<\kappa<\min(\alpha/4,\theta\xi/2)$ 并用 Markov 即得 (2)。

## 对一棵给定的分块树

例如取从整表向下的任一有限分块树。每份子块有不多于 $C_0 N2^{-\alpha m}$ 个位置，$m$ 为其深度，每个结点子块数不超过 $C_0(m+2)^{C_0}$。子块之间允许重叠。可给每个结点 $P$ 指定一个全表集合 $\mathcal G_P$，使
$$
 \begin{aligned}
    &\mathcal G_P\subset\{V\le\delta\},\qquad
                            \mu(\mathcal G_S)\ge3/4,\\
    &x\in\mathcal G_P,\quad Q\text{ 为 }P\text{ 的子块}
        \quad\Longrightarrow\quad
        \Pr_\mu(\mathcal G_Q\mid x_{S\setminus Q})\ge3/4.
 \end{aligned}                                                       \tag{5}
$$
这里 $\mathcal G_Q$ 对每个树结点独立指定，哪怕两处的块集合相同。确实，取 $\delta_0=\delta/2$，$\delta_{m+1}-\delta_m=c_4 2^{-\kappa m}$，使 $\delta_m\le\delta$。由下至上定义 $\mathcal G_P$ 为 $\{V\le\delta_m\}$ 再交上 (5) 第二行的各条件。记 $e_P=\mu(\{V\le\delta_m\}\setminus\mathcal G_P)$。由重抽 $Q$ 得
$$
             e_P\le 4\sum_{Q}
                    \big[e_Q+C\exp(-c 2^{\kappa m}/T)\big] .
$$
确实，如果某项的条件失败率大于 $1/4$，则可乘四以上盖为在本来 $V\le\delta_m$ 时重抽落到坏表的概率，重抽后 $V>\delta_{m+1}$ 时用 (2)。叶块 $e_P=0$。由每层结点数增长上盖，取 $T$ 足够小使根块 $e_S<1/8$，再用 (1) 即得 (5)。这给出沿代表图样逐次改用一块条件律的稳定性，不表示在一张任意指定的外表上有保序性。
