# 独立高斯平滑的总精度界

接 10 端[有限表高斯平滑 (1)–(8)](../../../20261211-ising-c4-10-replica-coupling/tilt/gaussian.md)。沿用该稿抽象假设，删去噪声中的 $\sqrt{\log(2+n)}$，并允许各坐标精度不同。关键是在原来独立的高斯噪声上做有方向的输运。坏区域的误差按有界 Lipschitz 函数的范数缩小，故可以用压缩映射消去。只用原表的正关联，不要求任意有号倾斜后仍有关联性。

## 有限表定理

设 $S\in\mathbb R^n$，$B$ 为实随机变量，$(S,B)$ 和 $(-S,-B)$ 同律，$|B|\le b$。$S$ 正关联。以 $M(v)=E e^{v\cdot S}$、$m(v)=E_v S$、$\psi(v)=E_v B$ 表实指数倾斜的配分与均值，假定配分处处有限。对某些 $a,V>0$，全部 $v\in\mathbb R^n$ 及 $h\ge0$ 满足
$$
 \max_i\operatorname{Var}_v S_i\le V,\qquad
 M(h+v)M(h-v)\le M(h)^2 M(v)^2,\qquad
 \psi(h)\ge a\min(1,\|h\|_1).                                       \tag{1}
$$
令 $G\sim N(0,I_n)$ 与 $(S,B)$ 独立，$\eta_i>0$，置
$$
   t=\Big(\sum_i\eta_i^2\Big)^{1/2},\qquad
   X=G+\eta S,\qquad Z_i=X_i/\eta_i=S_i+G_i/\eta_i .
$$
$\eta S$ 等向量乘法均按坐标。以下常数只依赖 $a,b,V$。

**结论。** 有固定 $c_0,c>0$，当 $t\le c_0$ 时，任意逐坐标递增可积函数 $F$ 均有
$$
 \boxed{\quad
 E[B F(Z)]\ \ge\ c
  \sup_{\substack{\|Q\|_\infty\le1\\
             |Q(x)-Q(y)|\le\|\eta(x-y)\|_1}}
          |\operatorname{Cov}(Q(X),F(Z))|\ \ge0 .
 \quad}                                                             \tag{2}
$$
特别，对任意 Borel 上集 $U$，$p=\Pr(Z\in U)$，
$$
          E[B\mathbf1_{\{Z\in U\}}]\ge
                \frac{c'\min(p,1-p)}{\sqrt{\sum_i\eta_i^{-2}}}.      \tag{3}
$$
同噪声标准差 $\lambda$ 的情形，条件就是 $\lambda\ge C\sqrt n$。10 端的[重复坐标](../../../20261211-ising-c4-10-replica-coupling/tilt/repeat.md)说明在 (1) 下这一阶一般不能降低。

## 倾斜坐标和条件均值

令 $J(x)=E[B\mid X=x]$，用高斯卷积的光滑版本。对每个 $x$ 唯一取 $k=k(x)$ 使
$$
                        \eta x=k+\eta^2m(k).                       \tag{4}
$$
它是 $\log M(k)+\sum_i(k_i-\eta_i x_i)^2/(2\eta_i^2)$ 的驻点。每个 $\partial_j m_i$ 的绝对值至多为 $V$。因此 $Vt^2\le1/2$ 时
$$
              \|k(x)-k(y)\|_1\le2\|\eta(x-y)\|_1 .
$$
给定 $X=x$ 后，$(S,B)$ 的律是原来 $k$ 倾斜的律再乘
$$
                    \exp\{-\|\eta(S-m(k))\|_2^2/2\}
$$
并归一，分母至少为 $1-Vt^2/2$。故有
$$
    |J(x)-\psi(k)|\le C t^2,\qquad
    E[|S_i-m_i(k)|^2\mid X=x]\le C,\qquad
    |\partial_i J(x)|\le C\eta_i .                                 \tag{5}
$$
导数用条件协方差 $\eta_i\operatorname{Cov}(B,S_i\mid X=x)$。每个 $S_i-m_i(k)$ 在 $k$ 倾斜下有参数 $V$ 的次高斯上盖，沿实轴积分二阶导数即可，故其绝对值的任一固定指数矩在该条件律下也有常数上盖。

对 $\delta>0$ 令
$$
                 E_\delta=\{v:M(2v)\le1+\delta^2\}.
$$
这是对称闭凸集，含半径只依赖 $\delta,V$ 的一范数球。后者由 $\log M(v)\le V\|v\|_1^2/2$ 得到。采用 10 端[有号扰动 (3)–(4)](../../../20261211-ising-c4-10-replica-coupling/tilt/gaussian.md#一块允许有号扰动的凸集)中的推导，对 $v\in E_\delta,\ h\ge0$ 有
$$
        |\psi(\pm h+v)-\psi(\pm h)|\le C\delta,\qquad
                         \max_i|m_i(v)|\le C\delta
                        \qquad(0<\delta<1).
$$
确实 $dP_{h+v}/dP_h$ 与一的二次距离由 (1) 至多为 $C\delta$，负号用翻号性。$h=0$ 时再对 $B S_i$ 用一次 Cauchy，且由 (1) 有 $E B S_i\ge a$。因此可取固定小 $\delta_1$，使
$$
         \partial_i J(x)\ge (a/2)\eta_i
                     \quad(\eta x\in E_{\delta_1},\ t\le c_0).
                                                                    \tag{6}
$$
这里直接在 $\eta x$ 倾斜后乘 $\exp(-\|\eta S\|_2^2/2)$。由各坐标均值和方差上盖，其密度与一的二次距离为 $O(t)$，足以比较所需条件协方差。

## 正负两侧保留的区域

预定小数 $e'>0$，取对称闭凸集
$$
        C_* = \tfrac12 E_{e'}\cap\tfrac14 E_{\delta_1},\qquad
        D_\pm(v)=\inf_{w\in C_*}\|(v-w)_\pm\|_1 .
$$
$D_+$ 递增，$D_-$ 递减，二者在一范数下均为一 Lipschitz。选固定 $\epsilon>0$ 充分小。若 $D_+(v)\le2\epsilon$，则 $v=-h+w+u$，其中 $h\ge0,w\in C_*,\|u\|_1\le3\epsilon$。由一范数内球及凸性可使 $w+u\in E_{e'}\cap\tfrac13 E_{\delta_1}$。
若 $v\notin\tfrac12 E_{\delta_1}$，则 $\|h\|_1$ 至少为 $\tfrac16 E_{\delta_1}$ 的一范数内球半径，故 $\psi(v)\le-\gamma$，$\gamma>0$ 固定。若在该大集合内，仍有 $\psi(v)\le C e'$。先依赖 $\delta_1,a,V$ 固定 $\gamma$，再使 $C e'\le\gamma/8$。对 $D_-$ 取反号有相反两项界。

写
$$
        H_\pm=\{x:D_\pm(k(x))\le\epsilon\},\qquad
         d(x,y)=\min(1,\|\eta(x-y)\|_1).
$$
在 $D_+(k(x)),D_-(k(y))\le 2\epsilon$ 且 $x\le y$ 时，
$$
                       J(y)-J(x)\ge c_1 d(x,y).                    \tag{7}
$$
若 $k(x),k(y)$ 有一枚不属于 $\tfrac12 E_{\delta_1}$，由上述两侧界及 (5) 即得固定正差。若都属于，则 (4)、均值上盖和一范数内球使 $\eta x,\eta y$ 均属 $E_{\delta_1}$，在整段上用 (6)。这个证明没有假设 $k(x)$ 随 $x$ 逐坐标递增。

## 一个对小扰动稳定的递增延拓

给有界函数置
$$
        \|f\|_*=\max\left(\|f\|_\infty,\
                  \sup_{x\ne y}\frac{|f(x)-f(y)|}{\|\eta(x-y)\|_1}\right).
$$
取 $\rho>0$ 小固定。当 $\|f-J\|_*\le\rho$ 时，(7) 仍有同向非负性，因扰动的增量至多为 $2\rho d(x,y)$。有统一 $L<\infty$ 使
$$
     f(x)-f(y)\le L\min(1,\|\eta(x-y)_+\|_1)
                        \qquad(x\in H_+,\,y\in H_-).              \tag{8}
$$
确实，若 $\|\eta(x-y)_+\|_1\le\epsilon/2$，取 $y'=x\vee y$，则 $D_-(k(y'))\le2\epsilon$，所以 $f(x)\le f(y')$。其余用总上盖。

定义
$$
 \begin{aligned}
       I_f(y)&=\sup_{x\in H_+}
                      [f(x)-L\min(1,\|\eta(x-y)_+\|_1)],\\
       r_+(f)&=(f-I_f)_+,\qquad
       r_-(f)=(I_f-f)_+ .
 \end{aligned}
$$
$I_f$ 递增，$I_f\ge f$ 于 $H_+$，$I_f\le f$ 于 $H_-$。三者均有统一 $\|\cdot\|_*$ 上盖。$f\mapsto I_f$ 对上确界范数为一 Lipschitz，两项残差为二 Lipschitz。尤其 $r_\pm(f)$ 在各自 $H_\pm$ 上严格为零。以下将正残差往下推，负残差往上推。

## 原高斯上的保序位移

定义
$$
     h_\pm(g)=\frac{\exp(D_\pm(\eta g)/t)}
                       {E\exp(D_\pm(\eta G)/t)} .
$$
两份分母均有统一上盖。确实
$$
       E_G M(c\eta G)= E\exp\{c^2\|\eta S\|_2^2/2\}\le1+C_c t^2
$$
对每个固定 $c$ 成立，用权 $\eta_i^2/t^2$ 做凸平均，再用各站零场次高斯尾。故 $t$ 足够小时，$\eta G$ 落在 $C_*$ 的概率至少一半。$D_\pm(\eta G)/t$ 对标准高斯的欧氏 Lipschitz 常数至多为一，中位数为零，标准高斯集中即给指数矩上盖。

有确定映射 $T_\pm$，将标准高斯 $\gamma_n$ 送到 $h_\pm\gamma_n$，并满足
$$
      T_+(g)\ge g,\qquad T_-(g)\le g,\qquad
      \|\eta(T_\pm(g)-T_\pm(g'))\|_1
                              \le C\|\eta(g-g')\|_1 .               \tag{9}
$$
这里只说位移逐项同号，不要求映射本身保逐坐标序。给出热流证明。取 $h$ 为其中一份，$h_s=P_s h$ 为 Ornstein–Uhlenbeck 半群，即在 $e^{-s}g+\sqrt{1-e^{-2s}}\,G'$ 上平均。令 $v_s=-\nabla\log h_s$。其各分量对 $h_+$ 非正，对 $h_-$ 非负，且
$$
        |(v_s)_i|\le e^{-s}\eta_i/t,\qquad
     \sum_j\eta_j|\partial_i (v_s)_j|
                  \le C\eta_i e^{-2s}/\sqrt{1-e^{-2s}} .            \tag{10}
$$
首式由 $|\partial_i h|\le(\eta_i/t)h$ 的弱导数版。对 $\partial_i h_s$ 再沿任一欧氏单位方向 $u$ 求导，对高斯核做一次分部积分。将绝对值除以 $h_s$ 后，上盖为
$$
     \frac{\eta_i}{t}\frac{e^{-2s}}{\sqrt{1-e^{-2s}}}\,
        \frac{E[|u\cdot G'|h(e^{-s}g+\sqrt{1-e^{-2s}}G')]}
                         {h_s(g)} .
$$
分式由 Cauchy 一致有界，因为 $\log h$ 在欧氏距离下为一 Lipschitz，故分子中的密度除以均值后二阶矩有统一上盖。求 $\log h_s$ 的二阶导数时的乘积项也有同一界。对欧氏行范数再乘 $\|\eta\|_2=t$ 给出 (10)。

速度的范数及 Lipschitz 常数均对 $s\in(0,\infty)$ 可积。$h_s\,d\gamma_n$ 满足速度 $v_s$ 的连续性方程，因为密度相对 Lebesgue 测度的时间导数为 $\operatorname{div}(\gamma_n\nabla h_s)$。在任意正起止时间之间用常微分方程特征线，再把起点送到零、终点送到无穷，得到送 $h\gamma_n$ 到 $\gamma_n$ 的流。两向映射在极限存在并互逆，由 (10) 积分和 Gronwall 即得。端点的弱收敛由半群公式。取其逆流即得 (9)，位移方向由 $v_s$ 的同号性。

## 条件放大与有界 Lipschitz 余项

令 $H^\pm(x)=E[h_\pm(G)\mid X=x]$，符号上标与区域下标区分。给定 $x$ 后
$$
                 \eta G=k-\eta^2(S-m(k)).
$$
故由 Jensen、(5) 和 $h_\pm$ 的分母界，
$$
     H^\pm(x)\ge c\exp(D_\pm(k(x))/t-Ct),\qquad
            |\partial_i\log H^\pm(x)|\le C\eta_i/t .              \tag{11}
$$
为证导数上盖，$h_\pm(x-\eta S)$ 关于 $x_i$ 的直接对数导数绝对值至多 $\eta_i/t$。后验概率核求导另给 $\eta_i$ 乘 $S_i$ 在后验再用 $h_\pm$ 加权前后的均值差。相对 $h_\pm(k/\eta)$，加权因子至多为
$$
                \exp\left(\sum_i\eta_i^2|S_i-m_i(k)|/t\right).
$$
其后验二阶矩有统一上盖，用权 $\eta_i^2/t^2$ 的凸平均及 (5) 后的指数矩。分母由 Jensen 有固定正下盖，故加权后每个 $S_i-m_i(k)$ 的绝对一阶矩有统一上盖，证明 (11)。遇到非光滑函数，沿单坐标线段先取绝对连续版本，积分核可逐段微分，亦可由 Lipschitz 差商取上盖。

对非负 $r$ 在对应 $H_\pm$ 上为零的情形，令
$$
   u=r/H^\pm,\qquad
   \mathcal T_\pm r(x)=E[u(T_\pm(G)+\eta S)\mid X=x].
$$
由 (9) 和 $S$ 与 $G$ 独立，对每个递增可积 $F$ 有
$$
 \begin{aligned}
    E[r(X)F(Z)]&=E[h_\pm(G)u(X)F(X/\eta)]\\
     &=E\big[u(T_\pm(G)+\eta S)
                     F((T_\pm(G)+\eta S)/\eta)\big]\\
     &\ \begin{cases}
           \ge E[(\mathcal T_+r)(X)F(Z)]& (+),\\
           \le E[(\mathcal T_-r)(X)F(Z)]& (-).
        \end{cases}
 \end{aligned}                                                      \tag{12}
$$
对 $F=1$ 取等，故可换为协方差。注意 (12) 用的是**独立高斯本身**的输运，未对 $X$ 的密度假设格条件。

由 (11)，在 $r$ 可非零的地方 $1/H^\pm\le C e^{-\epsilon/t}$。因此
$$
   \|\mathcal T_\pm r\|_\infty\le C e^{-\epsilon/t}\|r\|_\infty,
   \qquad
   \|\mathcal T_\pm r\|_*
                  \le C(1+t^{-1})e^{-\epsilon/t}\|r\|_* .          \tag{13}
$$
确实 $u$ 先满足这两界，$H_\pm$ 内用零延拓。对 $x$ 变化时把内层写成 $u(T_\pm(x-\eta S)+\eta S)$，固定 $S$ 的变动由 (9) 给出。后验核的导数另付 $\eta_i\|u\|_\infty E[|S_i-E[S_i\mid X]|\mid X=x]$，由 (5) 得到。两界对在 $H_\pm$ 为零的有号差同样成立，方向不等式只对非负 $r$ 使用。

## 消去余项

取 $\|Q\|_*\le1$，置 $J_0=J\pm(\rho/2)Q$，两种符号分别做。对闭球 $\|d\|_*\le\rho/2$ 取映射
$$
        d\longmapsto
        \mathcal T_+ r_+(J_0+d)-\mathcal T_- r_-(J_0+d).
$$
由 (13) 第二界，只要 $c_0$ 充分小，它取值仍在球内。由第一界及两残项对上确界范数的二 Lipschitz 性，它在球上对**上确界范数**严格压缩。该闭球在此距离完备，取不动点 $d$。令 $f=J_0+d$，由 (12)、
$f=I_f+r_+(f)-r_-(f)$ 和 $X$ 正关联，
$$
             \operatorname{Cov}(f(X),F(Z))
                       \ge \operatorname{Cov}(d(X),F(Z)).
$$
正关联只用在 $I_f$ 和 $F$ 上。约去 $d$，对两种符号即有 (2)。

若上集 $U$ 的概率 $p\le1/2$，置 $\tau=1/(8\sqrt{\sum_i\eta_i^{-2}})$，
$$
        Q(x)=\min\left(\tau,\inf_{y/\eta\in U}
                                       \|\eta(y-x)_+\|_1\right).
$$
则 $\|Q\|_*\le1$，在 $x/\eta\in U$ 时为零。若 $(x+\tau/\eta)/\eta\notin U$，则 $Q(x)=\tau$。平移 $\tau/\eta$ 后 $X$ 的律与原律总变差距离至多 $1/4$，只须在标准高斯上平移欧氏距离 $1/8$。故 $EQ(X)\ge\tau/4$，得 (3)。其余用翻号及补集。

## 两枚实际磁切线

取 10 端[高斯稿 (8)](../../../20261211-ising-c4-10-replica-coupling/tilt/gaussian.md#两张磁切线的应用)中的同一固定有界盒、两枚磁切线 $X_1,X_2$ 及 $n$ 枚非负概率窗 $f_i$。按该稿的候选前提，单窗方差均有同一上盖，$K_{X_2}\le M_0 K_{X_1}$。令 $S_i=X_1(f_i)+X_2(f_i)$。取同稿的 $B=(A+1)B_2-B_1$ 即满足 (1)。因此对任何 $\sum_i\lambda_i^{-2}\le c_0^2$ 和递增可积 $F$，
$$
       \mathcal L_{X_1} E_{X_2,G} F(S+\lambda G)
             \le(A+1)\mathcal L_{X_2} E_{X_1,G} F(S+\lambda G).    \tag{14}
$$
其中噪声独立于两场。仍须有统一固定单窗方差上盖，且这里只允许独立坐标噪声的总精度有充分小的上盖。即使是 (2) 的有余量版本，仍未给固定同协方差噪声在全部窗口上的比较。
