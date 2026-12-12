# 任意两层的质量图比较和磁列的图延拓

Lacia。采用[一次角铅笔 (1)–(5)](pencil.md)、[整数速度 (1)–(5)](integer.md)、[逆权有限层 (1)–(3)](../disk/inverse.md)及[层间伸缩乘子 (1)–(4)](../disk/schur.md)与各自候选输入。下文一律对完整的质量 $M$ 取图，最高自旋行也保留。记 $0\le k\le j$，$I_{jk}$ 为从 $H_k$ 到 $H_j$ 的原包含。前两节逐切线适用。

## 外侧能量

在 $H_j$ 中，定义
$$
    \mathcal V_j(s)=\overline{\{M w:\ w\in\operatorname{Dom}M,\
                      \mathbf1_{R_j\le s}w=0\}},\qquad
        E_j(s,u)=\|\operatorname{proj}_{\mathcal V_j(s)}Mu\| ,
                                   \qquad s>0 .
$$
若 $u\in H_k\cap\operatorname{Dom}M$，则
$$
 \boxed{\qquad
              E_j(s,I_{jk}u)\le E_k(s,u).
         \qquad}                                                    \tag{1}
$$
确实，低层支在 $R_k\le s$ 的向量升至高层仍支在 $R_j\le s$，故高层的外侧向量经 $I_{jk}^*$ 仍在低层外侧。$M I_{jk}^*=I_{jk}^* M$，所以将 (1) 左侧测试移到右侧即可。这个不等式用的是外侧**质量像的投影**，没有假设锐长度窗保质量图。

取固定非零实 $\chi\in C_c^\infty((0,1))$，$\chi_l(R)=\chi(\log R-l)$，用全轴图
$$
    \|u\|_{\mathfrak F_j}^2=\|u\|^2+
                   \int_{\mathbb R}e^{2l}\|M\chi_l(R_j)u\|^2\,dl .
$$
定义无穷值时的域约定同[一次铅笔 (2)](pencil.md)。存在只依赖窗的共同常数，使
$$
 \boxed{\qquad
   \|I_{jk} u\|_{\mathfrak F_j}\le C_\chi\|u\|_{\mathfrak F_k}
                      \qquad(0\le k\le j).
        \qquad}                                                     \tag{2}
$$
无需逐层相乘常数。

## 与光滑分割比较

证明 (2)。对任一层，若 $f$ 为实光滑紧窗，按整数速度稿的质量图有
$$
  \begin{aligned}
      \|M f(R)u\|^2
          &=\Re\langle Mu,M f(R)^2u\rangle
                                      +\| \sqrt T\, f'(R)u\|^2,\\
      \|M f(R)u\|&\le 2\|f\|_\infty\|Mu\|+2\|f'(R)u\|.
  \end{aligned}                                                      \tag{3}
$$
次式常数可扩大。确实令 $f=2\|f\|_\infty\sin g$，由型链式，$M e^{it g(R)}u$ 的模平方为二次多项式，二次系数 $\|\sqrt T g'(R)u\|^2$。非负性给根号差上盖。取正负一次参数作差得次式。各层仅用 $0\le T\le1$。乘子在零附近或大端取常数时适用同一式，可先减去常数或在远处作低代价的光滑截断。

先令 $u$ 是质量图向量，$R_k$ 在对数轴上有紧支撑。设 $v=I_{jk}u$，$a_l=\|M\chi_l(R_j)v\|$。在 (3) 首式的右边，$\chi_l(R_j)^2v$ 支在 $R_j>e^l$，故 $Mv$ 只须用外侧投影。再对 $\chi_l(R_j)v$ 作一次 (3) 次式，记 $b_l=e^{-l}\|\mathbf1_{\{l<\log R_j<l+1\}}v\|$，得
$$
       a_l^2\le C_\chi\big[E_k(e^l,u)(a_l+b_l)+b_l^2\big].
$$
这里已用 (1)。于是
$$
       \|v\|_{\mathfrak F_j}^2\le C_\chi
          \left(\|u\|^2+\int_{\mathbb R} e^{2l} E_k(e^l,u)^2 dl\right).
                                                                    \tag{4}
$$

取光滑单位分割 $\sum_{m\in\mathbb Z}\psi(x-m)=1$，$\psi$ 支在 $[-1,1]$，记 $u_m=\psi(\log R_k-m)u$。由 $M^2$ 的长度型局域性，满足 $m+1<l$ 的 $M u_m$ 对 $\mathcal V_k(e^l)$ 无贡献。局域性可直接由 $2(1-\cos(tM))/t^2$ 在两段之间为零，再令 $t\to0$。于是
$$
       e^l E_k(e^l,u)\le
                 \sum_{m\ge l-1} e^{l-m}\, e^m\|M u_m\| .
$$
指数核在单侧可和。另有
$$
        \sum_m e^{2m}\|M u_m\|^2\le C_\chi \|u\|_{\mathfrak F_k}^2 .
$$
具体在 $\psi(x-m)$ 上插入
$\|\chi\|_2^{-2}\int\chi(x-l)^2dl$。用 (3) 次式将 $\psi(\log R_k-m)\chi_l(R_k)$ 作用于 $\chi_l(R_k)u$，第一阶导数代价 $O_\chi(e^{-l})$，且 $|l-m|\le2$。由 Cauchy 及有界重叠即得。代回 (4) 给 (2)。

同一分割给一般 $\mathfrak F_k$ 向量的各个紧片属于质量图。以对数轴的扩大光滑内窗作逼近时，(3) 次式中导数代价仍为 $O(e^{-l})$，只在远端发生。故在 $\mathfrak F_k$ 图收敛，左侧图闭性给一般情形。以上常数与切线及层数无关。

## 全部层的传递图

现取磁逆权及[伸缩乘子 (1)](../disk/schur.md)的表示。以 $\mathcal F_j$ 表角域
$$
      \|a\|_{\mathcal F_j,p}^2
             =\|a\|^2+\|M(\chi(x)e^{ipx}a)\|^2,\qquad
        x=\log R_j,\qquad \mathcal F_j=\mathcal F_{j,0}.
$$
由[一次铅笔 (2)](pencil.md)的 Plancherel 计算，所有层均有
$$
        \|u\|_{\mathfrak F_j}^2=
                   \int \|\widehat u(p)\|_{\mathcal F_j,p}^2\,dp .
$$
因此 (2) 给几乎处处实频率上的共同上盖
$$
 \boxed{\begin{aligned}
      \|V_{jk}(p)a\|_{\mathcal F_j,p}
           &\le C_\chi\|a\|_{\mathcal F_k,p},\\
      \|V_{jk}(z)a\|_{\mathcal F_j}
           &\le C_\chi' |z+i|^2\|a\|_{\mathcal F_k}
                                       \qquad(\Im z>0).
 \end{aligned}}                                                      \tag{5}
$$
第二式按一次稿 (5) 同一 Poisson 论证，使用普通空间 $V_{jk}(p)$ 为等距，且两层图的实相位代价均只用 $T_j,T_k\le1$。它也给角图值的全纯性。没有对相反方向 $I_{jk}^*$ 给出全部层一致的完整质量图上盖。

## 磁列越过负高度

记 $v_j(z)=V_{j0}(z)a_0$，$a_j$ 为[伸缩乘子稿 (1)](../disk/schur.md)的磁角向量。取该稿 (3) 的余幂 $\eta>0$，必要时减小使 $\delta+\eta<1$。有
$$
 \boxed{\quad
    v_j:\{\Im z>-\delta-\eta\}\longrightarrow\mathcal F_j
        \ \text{全纯},\qquad v_j(-i\delta)=a_j .
      \quad}                                                        \tag{6}
$$
此处固定 $j$ 后作延拓，$\eta$ 共同，负高度的范数上盖可依赖 $j$。

取任一固定实光滑对数窗 $\chi_0\ne0$ 支在 $(-2,-1)$。在该段读高层输出
$\chi_0(x)e^{izx}v_j(z)$。先设 $\Im z>0$，输入可用 $e^{izy}a_0$，$y=\log R_0$，在 $y<-3$ 光滑截断；只要截断改变处严格低于输出窗即可。由单向支撑和伸缩乘子的半轴公式，所得输出在所取窗上正是该向量。将输入以紧对数段和 $y\asymp\log T$ 的窗口分割，后者准确地取 $\psi(y-\log T)$，$T=e^m$，$m$ 为充分大的正整数。记对应的输入为 $u_T$，写 $\sigma=-\Im z$。在每个固定复紧集上，
$$
  \begin{aligned}
       \|M I_{j0}u_T\|&\le C T^{\sigma-1},\\
       \|\mathbf1_{R_j\le1} I_{j0}u_T\|
                                  &\le C_j T^{\sigma-\delta-\eta}.
  \end{aligned}                                                      \tag{7}
$$
首式由 $a_0\in\mathcal F_0$ 及几何伸缩，也可用零层的磁能量式。第二式用[伸缩乘子稿 (3)](../disk/schur.md)。令 $Z(y)=z_{e^y,0}$，则
$$
      u_T=\int\psi(y-\log T)e^{(iz-\delta)y}\,d Z(y).
$$
按谱积分或弱 Stieltjes 分部，分部后在截至 $R_j\le1$ 的输出上可扣去常向量 $z_{1,j}$。剩余项的范数至多 $C_j e^{-\eta y}$，得到 (7)。

在 (3) 次式取 $f(r)=\chi_0(\log r)$，导数支在 $r<1$，由 (7) 得
$$
    \|M\chi_0(\log R_j) I_{j0}u_T\|
         \le C_j\left(T^{\sigma-1}+T^{\sigma-\delta-\eta}\right).
$$
每枚紧分片是质量图中的整函数，右侧在 (6) 的各紧集局部一致可和。故所述输出在完整质量图全纯。再乘一份光滑紧窗在 $\chi_0$ 支撑上等于 $e^{-izx}$，由 (3) 可知 $\chi_0(x)v_j(z)$ 在该图全纯。换回任一等价角图，得 (6)，值在负高度与普通空间唯一延拓相符。

特别在相邻层，因 $\mathcal F_\pm$ 连续嵌入一次稿的 $\mathcal E_\pm$，以下两式可在共同延拓带同时使用，
$$
      Q_+(z)v_j(z)=Q_-(z)v_{j-1}(z),\qquad
                      V(\bar z)^*v_j(z)=v_{j-1}(z)
                              \quad(-\delta-\eta<\Im z<0).
$$
第一式自上半面沿磁列延拓，第二式来自[伸缩乘子稿](../disk/schur.md)的下半面公式。两者未给非磁输入的双侧全纯性。
