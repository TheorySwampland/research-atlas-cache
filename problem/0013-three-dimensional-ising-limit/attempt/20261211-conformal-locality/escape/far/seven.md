# 两磁点的双镜系数和七维 Fourier 正性

固定题定三维最近邻、单位键临界零场无限体积自由态，$X$ 为任意实际切线，以 $K_X(1)=1$ 归一。下文使用 t16y [双镜通道 (1)](../../../20261211-scale-rigidity/mirror/stress.md)、ising-trace [两磁点的剪切系数 (1)](../../../20261212-ising-trace-ward/shear.md)、06 [平面剪切 (1)–(3)](../../../20261211-c4-06-exterior-response/recovery/shear.md)、[远位置尾 (1)–(8)](../../../20261211-c4-06-exterior-response/recovery/far.md)及各自候选上游。另用[剪切谱上盖和下盖](../shear/projection.md)、[磁质量 (1)](../../light/scalar.md)。**不要求短距端有尺度律**。06 在短距端有尺度律时给出了预解波远位置首项的弱极限。这里的变化是保留一条实际切线的全部尺度，在远位置作共同幂误差的反演。

## 结论

用 $X_{[r]}=X(r\,\cdot)/\sqrt{K_X(r)}$。$c(X)$ 是
$$
   \frac{X(-r e_+/2)X(r e_+/2)-X(-r e_-/2)X(r e_-/2)}{K_X(r)}
          \ \sim\ r^3 c(X_{[r]}) T_{12}(0),\qquad
                  e_\pm=(e_1\pm e_2)/\sqrt2
$$
在远资料中的系数，误差按上述 ising-trace 稿 (1)。定义
$$
      H_X(r)=-r K_X(r)c(X_{[r]}),\qquad
      h_X=\frac1{128\pi^4}\mathcal F_{\mathbb R^7}[H_X(|\,\cdot\,|)] ,
$$
实线和高维变换均取 $e^{-ix\cdot p}$，逆变换带 $(2\pi)^{-n}$。则
$$
   \boxed{\qquad c(X)<0,\qquad h_X\text{ 是非零正温和测度} .\qquad} \tag{1}
$$
下页将证明 $h_X$ 在正半径上有实解析密度。

记 $U_p=J[(M^2+p^2)^{-1}]$，$J$ 为单磁质量嵌入，$\mu$ 为内部位置概率。取 $g\ge0$、$g\not\equiv0$、$g\in C_c^\infty(\mathbb R^\times)$，令
$$
 \begin{aligned}
       g_R(x)&=g(x/R),\quad
       a_R=\int_{\mathbb R}g_R(x) k_{2,X}(x)\,dx\asymp_g R^{-3},\\
       F_R(p)&=\langle U_p,\mu(g_R)U_p\rangle,\quad
       n_p=K_X(1/p)/p .
 \end{aligned}
$$
$k_{2,X}$ 是平面内单位无迹剪切二点的整面积分。对 $R\ge1$ 有
$$
 \boxed{\qquad
     \left|\left\langle a_R^{-1} F_R(|\,\cdot\,|)-h_X,f\right\rangle\right|
                    \le C_g R^{-\epsilon}\mathcal N(f)
                                  \quad(f\in\mathcal S(\mathbb R^7)) ,
       \qquad}                                                       \tag{2}
$$
某个 $\epsilon>0$ 和有限阶 Schwartz 半范数 $\mathcal N$ 对全部切线一致。$C_g$ 在固定紧环支撑和 $0\le g\le C,\ \int g\ge c_0>0$ 时可取 $C'(1+\|g'\|_\infty)$。

## 平面剪切的主项

以 06 [平面剪切稿 (1)](../../../20261211-c4-06-exterior-response/recovery/shear.md#陈述)的记号，$S_X(x;r)$ 为沿面内 $y$ 轴的一对磁点和高度 $x$ 上 $T_{xx}^{\rm tan}-T_{yy}^{\rm tan}$ 的平面积分，前一分量表示与 $y$ 垂直的面内方向。则对某 $\delta>0$，
$$
   \boxed{\quad
     \frac{\int g_R(x) S_X(x;r)\,dx}{a_R r^2}
              =\frac12 H_X(r)+
                    O_g\!\left((r/R)^\delta r K_X(r)\right).
       \quad}                                                       \tag{3}
$$
先设 $r\ll R$。用两条面内正交轴交换后的差，再除以二。依[远尾稿 (5)](../../../20261211-c4-06-exterior-response/recovery/far.md#平面积分剪切的小距离估计)同一归一，此时 $T_{12}$ 取 $(T_{yy}^{\rm tan}-T_{xx}^{\rm tan})/2$，其平面积分二点为 $k_{2,X}/2$。故主项为 $-r^3K_X(r)c(X_{[r]})k_{2,X}(x)/2$。对距磁对中点 $d$ 的应力，余项先在距中点 $d/2$ 处投到外资料，以上述双镜幂界及[点插入 (1)](../../local/point.md)得绝对误差
$C K_X(r)(r/d)^{3+\delta}d^{-3}$。
在平面积分即有 (3)。若 $r\gtrsim R$，由 06 [平面剪切 (8)](../../../20261211-c4-06-exterior-response/recovery/shear.md#反演与零高度)及滑动幂，$|S_X(x;r)|\le C K_X(r)/r$。于是除过 $a_R r^2$ 的项至多 $C R^4K_X(r)/r^3$，同样够用。故 (3) 右端误差亦可改取 $C_g\min(1,(r/R)^\delta) r K_X(r)$。

令 $D_R(p)=\int g_R(x)\|G_p(x)\|^2dx$，$G_p$ 为 06 平面剪切稿 (2) 的向量。六维变换给
$$
    \mathcal F_6^{-1} D_R
         =\frac{a_R}{32\pi^4}\,[H_X(|\,\cdot\,|)+E_R(|\,\cdot\,|)],
      \qquad |E_R(r)|\le C_g(r/R)^\delta r K_X(r).                  \tag{4}
$$
$D_R$ 在频率上按径向函数读。等式在整空间的温和分布中成立，包含零频。

## 沿一维频率积分

取 $B_R(p)=\frac2\pi\int_{\mathbb R}F_R(\sqrt{p^2+k^2})dk$。将证明
$$
       a_R^{-1}\int_{\mathbb R^6}
          |B_R(p)-D_R(p)|(1+|p|^2)^{-7/2}dp\le C_g R^{-\epsilon}.  \tag{5}
$$
由 06 [远尾稿 (8)](../../../20261211-c4-06-exterior-response/recovery/far.md#消去一维平移)，写
$w_{p,t}=J[(M^2+p^2)^{-1/2}e^{-|t|\sqrt{M^2+p^2}}]$。则
$$
  D_R(p)=\int\langle w_{p,t},\mu(g_R(x+t))w_{p,t}\rangle dt,\quad
  B_R(p)=\int\langle w_{p,t},\mu(g_R(x))w_{p,t}\rangle dt .
$$
绝对上盖为 $C_g p^{-3}n_p$，在 $|t|\ge T$ 的部分可另乘 $C e^{-pT}$，由[磁谱增长](../../light/scalar.md)按质量带求和。另取 $g_1\ge0$ 光滑紧支离零，在 $g$ 支撑的固定邻域为一，将 $D_R$ 对应量记作 $D_{1,R}$。由 (4) 的加强误差有
$$
    \int_{\mathbb R^6}D_{1,R}(p)(1+|p|^2)^{-7/2}dp\le C R^{-3} .
$$
确实该权的逆变换是常数乘 $e^{-|x|}$，可由 Gamma 积分及 Gaussian 变换得到。若需先取 Schwartz 测试，可将权乘 $e^{-\varepsilon |p|^2}$，对应以热核卷积 $e^{-|x|}$，$0<\varepsilon\le1$ 下仍有共同指数上盖。由 $r K_X(r)$ 在六维原点的局部可积性即可去掉。

取 $3/(2+2\alpha)<\theta<1$，$\alpha>1/2$ 为磁滑动下幂。在 $|p|\le R^{-\theta}$，$n_p\le C p^{2\alpha-1}$，故 (5) 左端的这部分为 $O(R^{3-\theta(2+2\alpha)})$。在补段取 $T=R^{(1+\theta)/2}$。当 $|t|\le T$ 且 $R$ 充分大，
$$
          |g_R(x+t)-g_R(x)|
                     \le \|g'\|_\infty R^{-(1-\theta)/2}g_1((x+t)/R).
$$
故用 $D_{1,R}$ 的加权上盖即可。其余 $|t|>T$ 使用 $e^{-|p|T}$，得任意逆幂小。由此得到 (5)。有界 $R$ 段按普通上盖调整常数。

## 七维恢复

$F_R(p)\le C_g p^{-4} n_p$，故七维中原点局部可积。在六维变量 $p$ 和另一频率 $k$ 中积分掉 $k$，正好给 $\pi B_R(p)/2$。因而对七维径向 Schwartz 函数 $\phi$，
$$
  \left\langle \mathcal F_7^{-1}F_R,\phi\right\rangle
       =\frac{|S^6|}{4|S^5|}\,
              \left\langle \mathcal F_6^{-1}B_R,
                             |\,\cdot\,|\,\phi(|\,\cdot\,|)\right\rangle .
                                                                    \tag{6}
$$
右端按 Fourier 配对。可先将 $F_R$ 乘七维 $e^{-\varepsilon |p|^2}$，此时反变换为连续径向函数，其在六维平面上的限制是对应六维反变换除以四。用两种维度的极坐标即得 (6)。去掉 Gaussian 时用
$$
    |\mathcal F_6[|x|\phi(|x|)](p)|\le
                         C_\phi(1+|p|^2)^{-7/2} .
$$
具体把 $|x|\le1$ 分成二幂环。半径 $b$ 的一片用八次分部得 $C_\phi b^7(1+b|p|)^{-8}$，求和即得该界。无穷端直接用快降。$C_\phi$ 只需有限阶半范数，且 $B_R$ 对应权可积。对 $D_R$ 用 (4) 时，该非光滑测试也可先取热核卷积，由刚得的 Fourier 上盖和实空间的可积支配取极限。

将 (5) 用于 (6)，再代 (4)。由环带误差 $R^{-\delta}r^{1+\delta}K_X(r)$ 的温和分布上盖，得到 (2)，其中可取
$$
           \epsilon=\min\{\delta,\ (1-\theta)/2,\
                                      \theta(2+2\alpha)-3\}>0 .
$$
对一般测试先取球面平均。由 (2)，$h_X$ 为正温和测度。因 $c$ 连续且不为零，沿每条连通伸缩轨道有固定符号。若为正，$H_X$ 在全部正半径为负，以 Gaussian 测试 $h_X$ 得负数，矛盾。因此 $c(X)<0$ 且 $h_X\ne0$。这证明 (1)。该符号不要求先找到任何有尺度律的实际切线。
