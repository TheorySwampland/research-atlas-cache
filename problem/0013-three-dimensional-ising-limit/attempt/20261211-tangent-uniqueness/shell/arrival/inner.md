# 两个符号共用一枚上半面等距边值

Lacia，t16v。采用[定宽 (1)–(4)](packet.md)和[平均空间 (1)–(3)](space.md)的实际切线与候选输入。下文的实变量 $r$ 取正负两侧，$r^2=E-M$。单取一侧会失去负半轴的等距条件。

## 平移的谱表示

在 $\mathcal L$ 中同时保留
$$
          \mathcal J_\pm v=[e^{\pm it F}v] .
$$
对负号，定宽稿的 (3) 同时包含两个符号，换 $h$ 可提取负支。内端用 (4) 的负轴，即令 $r=-F$，半波仍是 $e^{itr}$。所以两份都在 $\mathcal L$，可分版本取含这两份。相互正交，因它们在 $S_u$ 的谱分别位于正负开半轴，$F$ 无零原子。每份均是等距。

用 Weyl 关系的重数表示，取一份 Hilbert 空间 $\mathcal O$ 使
$$
 \mathcal L=L^2(\mathbb R,dr;\mathcal O),\qquad
 (S_u w)(r)=e^{iur}w(r),\qquad (W_s w)(r)=w(r+s).
                                                                  \tag{1}
$$
即强连续 Weyl 对的 Stone–von Neumann 定理，允许任意可分重数。这里 $R=-i\partial_r$。在两份输入空间的直和上取如下到 $L^2(\mathbb R;\mathcal I)$ 的酉表示，仍以 $\mathcal I$ 表定宽稿的质量、重数及两角行之和。置 $a=\sqrt{2M}$，$n=|j+m|$，
$$
 \begin{aligned}
    T(r)&=\left(\frac{r-ia}{\operatorname{sgn}(r)\sqrt{r^2+a^2}}\right)^n,\\
    h(r)&=
    \begin{cases}
       T(r)H_{v_+}(r),& r>0,\\
       -i\,T(r)H_{v_-}(-r),& r<0 .
    \end{cases}
 \end{aligned}                                                     \tag{2}
$$
记 $\mathcal U h=\mathcal J_+v_++\mathcal J_-v_-$。因交织 $S_u$，这是逐纤维等距 $\mathcal U h(r)=U(r)h(r)$。下面证明
$$
  \boxed{\quad U\in H^\infty(\mathbb C_+;
                 \mathcal B(\mathcal I,\mathcal O)),\qquad
          \|U(z)\|\le1,\quad U(r)^*U(r)=1
                        \quad\text{几乎所有实 }r .
     \quad}                                                        \tag{3}
$$

## 全轴因果性

在定宽稿 (4) 给 $w$ 的全轴延拓 $W$ 中，$z$ 从下半面到负轴，$\sqrt z$ 给 $-i$，两多项式的符号为 $(-1)^{l+n}=1$。故 (2) 的相位正是 (4) 在两岸所需者。以同一个 $w$ 测两份波之和，得到
$$
  \left\|\mathbf1_{R_t\le \ell}
    (e^{itF}v_++e^{-itF}v_-)\right\|^2
                  \le 2\int_{s\le\ell}\|\widehat h(s)\|^2 ds .
$$
先用连续紧谱窗、再穷尽，在 (1) 中得
$$
            \|\mathbf1_{s<\ell}\widehat{\mathcal U h}\|^2
                       \le2\|\mathbf1_{s\le\ell}\widehat h\|^2.
                                                                  \tag{4}
$$
特别 $\mathcal U$ 将上半面 $H^2$ 边值空间送入上半面 $H^2$，由等距性在这个空间仍是收缩。为说明 (3)，对固定输入列 $e$ 取 $h(r)=e/(r+i)$，将其像的 $H^2$ 延拓乘 $z+i$ 得 $U(z)e$。每个标量配对是一个 $H^2$ 函数乘 $z+i$，边值有界。可先除以 $1-i\epsilon z$ 使其在 $H^2$ 内，Poisson 上盖后令 $\epsilon\downarrow0$，故保留边值上盖。取可数稠密列再延拓，得算子范数上盖及弱全纯，局部 Cauchy 给强全纯。边值等距是原来的逐纤维等距。这里没有假设输出空间由这枚内函数充满。

## 输入的多项式

在 (2) 表示中 $\mathcal J_\pm$ 上的 $E,\mathbf p,C$ 分别为
$$
             r^2+M,\qquad r\, A(r),\qquad A(r)
              =T(r)\frac{\mathbf p}r T(r)^* .
                                                                  \tag{5}
$$
对负轴只需把平均稿末段的半波参数取负。$T(r)$ 在角行上对角。$(p_1+i p_2)/r$ 按 $m\mapsto m-1$ 移行，系数 $\operatorname{sgn}(r)\sqrt{r^2+2M}$。因此 $A_+(r)=A_1(r)+iA_2(r)$ 的系数在 $|j+m|$ 增加时是 $r-ia$，减少时是 $r+ia$。$A_-$ 为反向伴随移行，实边的逐行相反号系数。故两个 $A_i$ 都延成一次多项式，在质量正紧段、有界角行输入上
$$
                    A_1(z)^2+A_2(z)^2=z^2+2M .
                                                                  \tag{6}
$$
选另一个符号延拓会多一枚上半面 Blaschke 因子的幂。上面固定 (2)，以免将有零点的因子误作可逆。
