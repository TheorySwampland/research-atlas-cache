# 两枚实特征函数符号相反的面积

固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$。输入为[两团碰合 (3)][profile]、[两团酉块 (1)–(3)][scatter]、[实零点的定向 (1)–(3)][phase]、[二维坐标 (2)–(4)][chart]与[酉极分解 (5)][polar]。下文是这些候选前提下的推导。既不假设纯幂，也不假设高排名有统一根间距。

## 符号的极限

令 $M(v)=E\cos X(v)$，$f,g$ 为固定非零光滑非负紧支体窗，$g_R$ 为 $g$ 沿第一轴平移 $R$，$K=K_X(R)$。记
$$
       \mu_f=\sum_i a_i\,\delta_{x_i},\qquad
       \mu_g=\sum_j b_j\,\delta_{y_j},\qquad
             x_i=\alpha_i^{-1},\quad y_j=\beta_j^{-1}
$$
为两枚窗各自的**无穷远磁权**，坐标取正倒根，约定同[局部反演 (1)][inverse]。在 $x,y>0$ 处只需读两枚实特征函数，
$$
       M_\pm(x,y)=M(f/x\pm g_R/y),\qquad
       D_R(x,y)=\mathbf1_{\{M_+(x,y)M_-(x,y)<0\}} .
$$
换成 $\cos$ 与 $\sin$ 的配对，即为两正弦配对的绝对值大于两余弦配对的绝对值。则有
$$
    \boxed{\quad
         \frac{D_R(x,y)\,dx\,dy}{K\log(1/K)}
                            \ \longrightarrow\ \mu_f\otimes\mu_g .
      \quad}                                                         \tag{1}
$$
这里是开正象限上的局部弱收敛。还允许分别乘任一权
$$
           w_1(x,y)=\frac1{(1+x)(1+y)},\qquad
           w_2(x,y)=\frac{xy}{(x+y)^2}
$$
后对任意有界连续测试收敛，包括总质量。也可用
$$
           D_R^\pm=\mathbf1_{\{M_\pm M(f/x) M(g/y)<0\}}
$$
中的任一枚代替 $D_R$，同时将右侧乘 $1/2$。没有为未加权的无穷端断言有限总质量。

特别令 $w=w_1$。则左端仅用两枚特征函数，按自身质量定标后投到第一坐标，得到
$$
     \boxed{\quad
      \frac{\big(\int w(x,y)D_R(x,y)\,dy\big)\,dx}
                 {\iint w(x,y)D_R(x,y)\,dy\,dx}
           \ \longrightarrow\
             \frac{(1+x)^{-1}\mu_f(dx)}
                  {\int (1+s)^{-1}\,\mu_f(ds)} .
       \quad}                                                        \tag{2}
$$
分子只对 $y$ 积分，保留 $x$ 为测度变量。右侧与固定辅助窗 $g$ 无关，读到的每个正根权都严格正，最大支撑点就是 $F_X(f)$。因此只要 (2) 的极限的最大支撑点对一切归一实际切线一致，便由[首根恢复][first]得到同律。反向当然成立。这是选择问题的一种等价表述，未证明该点独立于格距列。

## 固定剂量

取正象限的任意紧矩形。写
$$
    m(x)=M(f/x),\quad n(y)=M(g/y),\quad
    h(x)=\mathcal L_X(\sin X(f/x)),\qquad
    k(y)=\mathcal L_X(\sin X(g/y)).
$$
按[局部反演 (3)][inverse]及翻号，在矩形上一致有
$$
      M_\pm=m n\mp K h k+o(K).
$$
若 $\min(|m|,|n|)$ 有正下界，便无贡献。只有一枚窗临近某根的区域，另一枚窗的模有正下界，故 $D_R^\pm$ 只能在宽 $O(K)$ 的条带内非零，因每个根简单。又有 $D_R\le D_R^++D_R^-$ 几乎处处。

在一枚交点 $(x_i,y_j)$ 周围，$h k$ 不为零。取独立坐标
$$
          p=m/h,\qquad q=n/k,\qquad
          \left.\frac{dx}{dp}\right|_0=a_i/2,\quad
          \left.\frac{dy}{dq}\right|_0=b_j/2 .
$$
根处导数见[磁权重 (1)][weight]。此时 $M_\pm/(h k)=pq\mp K(1+o(1))$，故 $D_R$ 介于 $|p q|<(1\pm\epsilon)K$ 的两枚指标之间，任意固定 $0<\epsilon<1$ 且 $R$ 充分大时成立。$D_R^+$ 只取 $p q>0$ 两个象限，$D_R^-$ 只取另两个象限。每个象限内在固定小正方形 $|p|,|q|<e$ 上有精确面积
$$
       |\{0<|pq|<s\}|_{\text{该象限}}
                    =s\left[1+\log(e^2/s)\right]\quad(0<s<e^2).
$$
除以 $s\log(1/s)$ 后，任一固定更小方形外的面积都趋零。故每个象限贡献 $a_i b_j/4$ 倍交点上的测试值，先让 $R\to\infty$ 再送 $\epsilon\downarrow0$。紧支测试仅遇有限个交点，得到 (1) 的局部结论。

## 密集零点的面积上盖

用[有号整数 (2)][phase]记
$$
       N_R^\pm(x,y)=k_X(f/x\pm g_R/y)-k_X(f/x)\mp k_X(g/y).
$$
各零集是二维零测集，可忽略。在固定 $y$ 上从 $x=\infty$ 开始将 $x$ 降到指定值，第一项的整数只在特征函数零点处逐枚增加。因此
$$
 \begin{aligned}
       D_R^\pm&\le |N_R^\pm|,\\
       N_R^\pm(x,y)&=
          \#\{v>x:M_\pm(v,y)=0\}-\#\{i:x_i>x\}.
 \end{aligned}                                                       \tag{3}
$$
这里 $y$ 略去 $n(y)=0$ 的位置。第二式只数有界剂量内的零点。注意正负两种情况沿第一窗都是同一取向，且在起点处 $k_X(\pm g_R/y)=\pm k_X(g/y)$。

对二幂 $\lambda,\mu>0$ 写
$$
       I_{\lambda,\mu}^\pm=
          \frac1{\lambda\mu}
          \int_{\mu}^{2\mu}\!\int_\lambda^{2\lambda}
                                |N_R^\pm(x,y)|\,dx\,dy .
$$
令 $l(v)=\min(1,v^{-1})$，$L(v)=\int_0^{1/v}\min(1,s)\,ds/s$。则
$$
 \boxed{\quad
   I_{\lambda,\mu}^\pm
       \le C K L(\lambda)L(\mu)
          [\,1+\log(1/K)+|\log\lambda|+|\log\mu|\,] .
      \quad}                                                         \tag{4}
$$
证明见下节。若 $\lambda,\mu$ 同时超过固定常数，则 $I_{\lambda,\mu}^\pm=0$，因为源方差一致小于一，从零到该源不遇根。故 (4) 乘 $\lambda\mu w_1$ 或 $\lambda\mu w_2$ 再除以 $K\log(1/K)$，均有不依 $R$ 的二幂可和上盖。事实上 $v L(v)=v(1+\log(1/v))$ 于 $v\le1$，在 $v\ge1$ 为一；仅一枚变量大时两种权都至少再给大变量的倒数乘固定常数。由 (3) 及 $D_R\le D_R^++D_R^-$，这就将局部结论扩张为上述加权结论。

## 条数差的原函数

在 (3) 固定 $y$，任取 $|\phi|\le1$ 支在 $[\lambda,2\lambda]$，令
$$
        P(v)=\lambda^{-1}\int_0^v\phi(x)\,dx .
$$
将 (3) 第二行乘 $\phi$ 再按 $dx/\lambda$ 积分，得到两份根表的 $P$ 读数差。对 $v$ 取光滑二幂单位分割，令 $P_\Lambda(v)=P(v)\chi(v/\Lambda)$，$\chi$ 支在 $[1/2,2]$。只需 $\Lambda\ge\lambda/2$。把 $v=\Lambda\tan(\theta_1/2)$ 代入，每个 $P_\Lambda$ 都是支在固定上半圆内的 Lipschitz 函数，常数统一。确实 $\Lambda$ 远大于 $\lambda$ 后 $P$ 已取常数。这里不能直接把 $v>x$ 的跳跃函数放到闭圆周上，那会在无穷端引入新的跳跃。

取[二维坐标 (2)–(4)][chart]的 $U$，剂量为 $1/\Lambda,1/\mu$。令 $y=\mu\tan(\theta_2/2)$，第二块角对 $M_-$ 取 $z=e^{-i\theta_2}$，对 $M_+$ 取 $z=e^{i\theta_2}$。事实上整体翻号令第一块对应 $-f/v$，第二块为 $+g_R/y$ 或 $-g_R/y$。同一 Cayley 公式给根条件，固定 $z$ 后，$e^{i\theta_1}$ 为[极分解稿 (2)][polar]的 $S(z)$ 的特征值。核只有一维，由单根或[带标秩一式 (1)][marker]。独立版取 $U^0_{11}$。于是该片的读数差为
$$
     \operatorname{Tr}[P_\Lambda(S(z))-P_\Lambda(U^0_{11})] .
$$
这里简写角代换后的函数。按[极分解稿 (4) 的迹估计][polar]，绝对值至多 $C\|S(z)-U^0_{11}\|_1$。若 $\phi$ 不光滑，可先将角函数在同一稍大圆弧内磨光并保持 Lipschitz 上盖，谱只有有限个参与，结论仍成立。因此该上界允许逐个 $y$ 取 $\phi=\operatorname{sign}N_R^\pm$。

照[计数变差 (5)–(6)][count]，有
$$
       t=C\sqrt{K l(\Lambda)l(\mu)},\qquad
       n=C(1+\min(\Lambda,\mu)^{-4/3}),\qquad
       \|V_1-U^0_{11}\|_1\le C K l(\Lambda)L(\mu)
$$
可作[极分解稿 (5)][polar]中的非对角界、局部谱数界与第一块距离界。由 $dy/\mu$ 与角度可比，该片对 $I_{\lambda,\mu}^\pm$ 的上盖为
$$
      C\left[t^2\log(e n/t^2)+K l(\Lambda)L(\mu)\right].
$$
对 $\Lambda\ge\lambda/2$ 求和，$\sum l(\Lambda)\le C L(\lambda)$，$\sum l(\Lambda)|\log\Lambda|\le C L(\lambda)(1+|\log\lambda|)$，得到 (4)。这一步使用的是核函数的迹积分，未按高剂量的逐个根距付费。

[profile]: ../sector/profile.md
[scatter]: ../sector/scatter.md
[phase]: ../../../20261211-scale-rigidity/zero/phase.md
[chart]: chart.md
[polar]: polar.md
[inverse]: inverse.md
[first]: ../first-zero.md
[weight]: ../sector/satellite.md
[marker]: ../../../20261211-c4-01-dilation-order/polar/marker.md
[count]: count.md
