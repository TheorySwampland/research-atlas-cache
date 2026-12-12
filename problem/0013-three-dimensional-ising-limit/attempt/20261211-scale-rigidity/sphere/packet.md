# 首态与磁点的单向高频谱

采用[带边复参数 (1)–(3)](sector.md)、[角频率 (3)–(5)](radial.md)各自注明的前提。沿用 $a=\lambda/2,\delta=\beta-1/2,\gamma=1-\delta$，$P$ 是一根水平轴上的动量，$k$ 为另一根，$p=\sqrt{P^2+k^2}$。$E$ 为物理能量 $A$ 的谱变量。以下前两节不假设角频率上盖或首谱恒定。

## 固定比例带

任取实或复 $f\in C_c^\infty((0,\infty))$，在 $R\to\infty$、$0\le h\le1/4$ 上有
$$
 \boxed{\begin{aligned}
  &R^{-a}\left\langle \xi(0),
             e^P f(P/R)e^{-h A/R}v\right\rangle\\
  &\hspace{9mm}=\frac{b(X)}{2^a\Gamma(a)}
                  \int_0^\infty f(x)x^{a-1}e^{-hx}\,dx
                    +O_f(R^{-\gamma}) .
 \end{aligned}}                                                     \tag{1}
$$
这里用内积对第二槽线性。虽然 $e^P$ 位于指数管边，乘 $f(P/R)$ 后只用有界的水平带，另一向的水平尾由[指数矩](tube.md)给出。$\xi(0)$ 的定义同[带边稿](edge.md#用两根水平动量支付高质量)。

证明时作 Fourier 反演 $e^x f(x)=\int e^{-iyx}g(y)\,dy$，其中 $g$ 是 Schwartz 函数。则左边就是
$$
        \int_{\mathbb R} g(y) R^{-a}
              H(1-(1+iy)/R,h/R)\,dy .
$$
固定 $R$ 可在带水平动量权的图上换序。[复参数 (3)](sector.md#扩大至抛物线宽度)的误差只付固定幂 $1+|y|$，用 $g$ 可积。主项按 Gamma 积分展开 $(1+h+iy)^{-a}$ 再反演即得。常数对全体实际切线一致，对 $f$ 支在固定紧段且足够多阶导数有共同上盖时亦一致。

特别地，用 $e^{hx} f(x)$ 替代 $f$ 得
$$
 \boxed{\quad
  R^{-a}\langle \xi(0),
          e^P f(P/R)(1-e^{-h(A-P)/R}) v\rangle=O_f(R^{-\gamma}).
       \quad}                                                       \tag{2}
$$
这是**有号配对**被压到光线 $E=P$ 的精度，不是该带上 $v$ 的正谱测度收敛。若 $b(X)=0$ 且 $\lambda\le2\beta$，每一固定窗的未除 $R^a$ 的 (1) 左边就是 $O_f(R^{2\beta-3/2})$，二幂可和。

## 非零幅度的必要代价

取 $0<c<C<\infty$，$B_R=\{c R<P<C R\}$，$Z_R=e^P{\bf1}_{B_R}v$。若 $b(X)\ne0$，则
$$
 \boxed{\qquad
    c_X\,\frac{R^{a+1/4}}{g_X(1/R)}
                \le\|Z_R\|\le C' R^{a-1/4}
                \qquad(R\text{ 充分大}) .
       \qquad}                                                      \tag{3}
$$
下盖可以损失一个任意小的幂后仅用最直接的 Cauchy，以下用角分布保留所写幂。

上盖用[单轴指数矩 (3)](tube.md)，取 $t=1-1/R$，在 $B_R$ 上 $e^{(1-t)P}$ 有界。下盖选固定非负、非零 $f$ 紧支在 $(c,C)$，用 (1) 的 $h=0$。需注意，只有上盖并不能把 $Z_R$ 的有效横宽定成 $\sqrt R$。为此将磁谱先分到 $p\le C'R$ 与 $p>C'R$，其中 $C'$ 充分大。后者因 $P\le C R$ 及 $v$ 的水平指数矩为 $O(e^{-c'R})$，在点配对中可付任意固定水平多项式。

在前者用极坐标 $P=p\cos u$。$v$ 的磁投影是转动不变的标量质量波，因磁嵌入交织转动，参见[单磁谱][mag]的正高度点波及平移循环子空间。对每个 $p,m$，把 $f(P/R)e^P$ 作角平均。若 $f$ 的支撑离 $c,C$ 有固定余量，则
$$
 \int |f(P/R)|e^P\,du
       \le C_f R^{-1/4}
                      \left(\int {\bf1}_{B_R} e^{2P}du\right)^{1/2}.
                                                                    \tag{4}
$$
具体地，若 $p\le CR$ 且左侧非零，则 $p\ge(c+\epsilon)R$，右侧根号至少 $c' e^p R^{-1/4}$，左侧至多 $C e^p R^{-1/2}$。若 $CR<p\le C'R$，右侧可在 $(C-\epsilon/2)R<P<(C-\epsilon/4)R$ 的角区下盖，角宽有正下界，左侧只到 $(C-\epsilon)R$。故 (4) 成立。用 (4) 再在质量与径长上 Cauchy，得配对至多
$$
   C_f R^{-1/4}\|Z_R\|
      \left(\int_{p\le C'R}\frac{d^2\mathbf p\,d\rho_X(m)}
                                  {\sqrt{p^2+m^2}}\right)^{1/2}
             +O(e^{-c'R})
       \ \le\ C_f R^{-1/4}g_X(1/R)\|Z_R\|+O(e^{-c'R}).
$$
最后一步用 $\rho_X([0,L])\le C L^{-1}K_X(1/L)$ 和滑动上幂。$m\le C'R$ 先付径向积分 $O(R)$，高质量各带再多付 $O(R/m)$，因 $2\beta-1<1$ 可和。合 (1) 得 (3)。

## 有角频率上盖时的倾斜态

若[角频率上盖 (3)](radial.md)成立，还可不损幂地对整个虚移取
$$
 \boxed{\qquad
       \|e^{(1-1/R)P}v\|\ge c_X\frac{R^a}{g_X(1/\sqrt R)}
                     \qquad(b(X)\ne0,\ R\text{ 充分大}).
       \qquad}                                                      \tag{5}
$$
直接取[带边系数 (2)](sector.md)，令 $t=1-1/R$，$r=(1-t^2)^{-1/2}\asymp\sqrt R$，将长度单位改为 $1/r$。令 $W=e^{tP}v/\|e^{tP}v\|$，以新单位中的光向推进 $U_\epsilon$ 作实推进，$\epsilon=r(1-t)$。由[归一能量 (5)](radial.md#虚水平位移)，$\langle U_\epsilon W,A_{\rm new} U_\epsilon W\rangle\le C$。

还需要横动量 $k_{\rm new}=k/r$ 的任意固定阶矩统一有界。对 $M(t)=\|e^{tP}v\|^2$，[指数矩 (1)](tube.md)给
$$
             |(\log M)'(t)|\le 2\lambda/(1-t^2).
$$
故从 $t$ 换到 $t'=\sqrt{t^2+c_0^2/r^2}$，$0<c_0<1$ 固定时，$M(t')/M(t)$ 有共同上盖。由径向性这正是 $W$ 上 $\exp(2c_0 k_{\rm new})$ 的均值，两符号均然，且推进保持横动量。这一步本身不用 (3) 的角频率上盖。

在新单位取 $s\in(\delta/2,1/2)$。点波对 $(1+A_{\rm new})^s(1+|k_{\rm new}|)^n$ 的图有界，$n$ 足够大。确实对 $k$ 加足够高的负幂后，质量 $\asymp L\ge1$ 时沿 $P$ 的积分至多 $C_s L^{-2s}$，还付 $L^{2\delta}$ 的质量上盖。低能用二维 $p^{-1}$ 可积。谱 Hölder、刚才的横动量矩和物理能量上盖给 $U_\epsilon W$ 的该图范数有界。原点磁波在实推进下不变，因此 $|\langle\xi_X(0),W\rangle|\le C g_X(1/r)$。再由 (2) 所引的带边展开，得到 (5)。这清楚地区分了 $1/R$ 与 $1/\sqrt R$ 两个磁单位。没有由磁幅度非零推出其达到定标等号。

[mag]: ../../20261211-conformal-locality/light/scalar.md
