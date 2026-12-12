# 抛物区域的角度核与实推进截断

Lacia，ising-06。沿用[小角稿](bridge.md)的 $K=K_r,\ V(s)=e^{isK},\ r=-d/3$。$\alpha_s$ 表 $\operatorname{Ad}V(s)$。采用 t16x [实空间半圈 (2)][wedge]（Git blob $b5f69893$）、[半壳稿 (4)][split] 及[开壳分隔][markov]的候选前提。以下两核用于[联合测试](lens.md)。各算子理想范数按 Hilbert 空间间的映射读，$\|\cdot\|_1,\|\cdot\|_2$ 分别为迹范数和 Hilbert–Schmidt 范数。

## 角度的代价

$P\subset\{x>d\}$ 是零时面上的有界开片，$\pi_P$ 是其磁迹律。假定能用 $n$ 枚中心在 $(x_i,y_i)$、边长 $c x_i$ 的方片覆盖，$c>0$ 取固定小常数。对 $0<t\le\pi/2$ 和固定整数 $m\ge0$，有
$$
   \boxed{\quad
    \big\|p\longmapsto E^m e^{-tK}p\Omega:
                          L^2(\pi_P)\longrightarrow\mathcal H\big\|_1
                        \le C_{d,m}\exp(C_m n/t^2).
   \quad}                                                            \tag{1}
$$
$p$ 为片迹乘法。允许先将每个 $p$ 作**同一份**实光滑小平移概率卷积，支撑半径 $<d/100$，常数不随磨光半径变坏。

先将楔顶向右移至 $r'=-d/5$，在该顶点只证 $m=0$。按[半圈稿][wedge]的欧氏旋转，$e^{-tK_{r'}}p\Omega$ 是将 $P$ 在 $(x,t_{\rm E})$ 面绕楔顶旋转 $t$ 后的同一片迹函数，条件到原零时整面的预测。对有界多项式逼近所需的 $L^2$ 结论由该稿 (2) 证明中的内角值及锐面表示得到。旋转后每点到零时面的距离为 $(x-r')\sin t$。

在这枚转动片与整面之间放一份开壳 $W$。可以按[两片稿](row.md#两份对称壳的几何)同样的无穷范数邻域构造。具体在转动的平面内以原方片稍扩大后的有限并为内片，向其法向也作加厚。厚度在每个点取当地欧氏时间高度的固定小倍数。用到内片的距离与欧氏时间高度之比在两个固定小正数间的开集为壳。高度在每枚方片内与 $x_i\sin t$ 可比。每片连同壳只需 $C(\sin t)^{-2}$ 枚边长为 $x_i\sin t$ 的固定小倍数的三维小盒覆盖，因沿片面有两维而法向厚度只有 $O(x_i\sin t)$。各个比较所需的正距至少是当地高度的固定正倍数。开壳分隔的传递先对固定几何作，距离可在转动坐标中取无穷范数，分隔层仍为有限个平面片，见[球壳修改][shape]。也可先在角度上作整体欧氏换轴。转动片的锐迹由内侧体柱二次逼近，原零面由外侧同理。

由条件独立，角度映射经 $L^2(W)$ 分解为两份预测。各自的联合律对边际乘积的密度至多 $\exp(C n/t^2)$，按[半壳 (4)][split]逐片比较即可。故两个预测皆为 Hilbert–Schmidt，得到 (1) 的迹范数。回到 $r$ 时多出的空间平移如[小角稿 (4)](bridge.md#一份真实代表)，产生阻尼 $e^{-(r'-r)D\sin t}$。若另有共同小平移，它与 $r'-r$ 合成后仍有 $c d$ 的楔余量，故可支付 $E^m$。对平移窗作一次积分即得 (1)。

## 固定宽度的模谱分割

记 $L=\log q\ge1$，以下假设 $n\le L$。取
$$
    \varphi(s)=\pi^{-1/2}\int_{-1/2}^{1/2}e^{-(s-x)^2}\,dx,
       \qquad R_j=\varphi(K-j),\quad j\in\mathbb Z .
$$
$\sum_j R_j=1$。写 $P(p)=p\Omega$，也允许上一节的共同磨光。则
$$
 \begin{aligned}
   \|E^m R_j P\|_1
   &\le C\exp\!\left(C n+C n^{1/3}(1+j)^{2/3}\right)
                                                   && (j\ge0),\\
   \|E^m R_j P\|_1&\le C\exp(C n-|j|)                && (j<0).
 \end{aligned}                                                        \tag{2}
$$
常数允许依赖 $d,m$。事实上 $e^{t(K-j)}\varphi(K-j)$ 在 $E^m$ 图上有共同上盖，逆 Fourier 变换的模乘 $e^{m|u|}$ 可积且对 $0\le t\le\pi/2$ 一致。实推进在图上至多付 $C_m e^{m|u|}$。故 (1) 给 $\exp(tj+C n/t^2)$。正端取 $t=\min(1,(n/(1+j))^{1/3})$，负端取一。由 (1) 同样可把 $R_j$ 换成 $e^{is(K-j)}R_j$，右侧多 $C_m e^{m|\Re s|+C_m|\Im s|^2}$。只用 $s$ 为实数和转移分部时此式还可直接由高斯核验证。

## Gaussian 平滑及其尾

设 $B$ 是公共光滑域上的算子，$\|B E^{-m}\|\le q^b$，$b$ 固定。定义
$$
     g(u)=\sqrt{N/\pi}\,e^{-Nu^2},\qquad
     g_c=\chi g,\qquad h=g_c-g,\qquad
     B_f=\int f(u)\alpha_u(B)\,du ,
                                                                     \tag{3}
$$
其中 $N=K_0 L$，$K_0$ 稍后选。给定任意小的固定 $a_0>0$，可取实偶 $0\le\chi\le1$，在 $[-a_0/2,a_0/2]$ 为一，在 $[-a_0,a_0]$ 外为零。对任意预定 $D_0>0$，$K_0$ 可充分大使
$$
 \boxed{\begin{aligned}
    \big\|\mathbf1_{\{K<0\}}(1+|K|) B_h P\big\|_2
                              &\le C q^{-D_0},\\
    \big\|\mathbf1_{\{K\ge0\}}e^{-tK} B_h P\big\|_2
                              &\le C q^{-D_0}\exp(C n/t^2),
                              \qquad 0<t\le1 .
 \end{aligned}}                                                       \tag{4}
$$
右侧指数内的 $C$ 不依赖 $K_0$。与之相对，不截断的整 Gaussian 有
$$
         \big\|e^{-tK}B_g P\big\|_1
                         \le C q^b e^{Nt^2}\exp(C n/t^2)
                                       \qquad(0<t\le1).             \tag{5}
$$
(4)–(5) 对每一份平移磨光成立，在下文只需要取磨光后的映射。对任意固定磨光半径，$P$ 在 $L^2(\pi_P)$ 上取值于任意阶能量图，因平移微分可落在卷积核上。最终上盖不含该半径。

先证 (5)。整函数
$$
             B_g(s)=\int g(u-s)\alpha_u(B)\,du
$$
在 $E^m\to\mathcal H$ 算子范数全纯，模至多 $Cq^b e^{m|\Re s|+N|\Im s|^2}$。在实轴为 $\alpha_s(B_g)$。因此
$$
                      e^{-tK} B_g P=B_g(it)e^{-tK}P .               \tag{6}
$$
先用 $K$ 有界谱支撑的输出测试延拓实轴恒等式，再穷尽输出即可。输入的 $E^m$ 图全纯性可由 (1) 中保留的平移余量取得，实边界在固定平移磨光后连续。具体地，共同小平移 $u$ 的推进给复平移因子，在将该平移与 $r'-r$ 合成后，其虚部在正能锥上有严格阻尼；对平移窗分部可在实边界保留任意固定阶能量导数。式 (1) 及 (6) 给 (5)。

## 尾的转移估计

取 $\tau=3/4$。将一枚有严格余量的固定实偶平台窗与 $M=\lceil L\rceil$ 枚半径 $c a_0/M$ 的 Gevrey 阶 $1/\tau$ 概率窗卷积，得 (3) 的 $\chi$。原窗可用区间指示。以下实数 $v$ 与非负整数 $l$ 满足 $|v|\le m+2,\ 0\le l\le2$。有
$$
 \big|\partial_\xi^l\widehat h(\xi+iv)\big|
       \le C\exp\!\left(-c_{a_0}N+C_{a_0} M
                            -c_{a_0} M^{1-\tau}|\xi|^\tau\right).
                                                                      \tag{7}
$$
为便于查验，先由紧支 Gevrey 窗分部并取最优阶得 $\widehat\chi$ 上盖 $C^M e^{-c M^{1-\tau}|\xi|^\tau}$，每个小窗的参数是 $\xi/M$ 的固定倍。固定虚部与两阶导数可用复圆 Cauchy。乘 $g$ 后在频率上同归一 Fourier 的高斯卷积，$h$ 再减去高斯。按 $|\eta|\le|\xi|/2$ 和其余分开高斯频率 $\eta$，得
$$
  C e^{C M}\left(e^{-c M^{1-\tau}|\xi|^\tau}
                         +e^{-c \xi^2/N}\right).
$$
另一方面在实位置上，$|u|<a_0/2$ 时 $h=0$，故有 $C e^{-c_{a_0}N}$。两上盖取小，用 $N\ge M$，若 $|\xi|\lesssim N$ 可由第一份位置小量支付 $c' M^{1-\tau}|\xi|^\tau$，若 $|\xi|>N$ 则 $\xi^2/N\ge M^{1-\tau}|\xi|^\tau$。调小常数给 (7)。

设 $Q_k=\mathbf1_{[k-1/2,k+1/2)}(K)$。对 $(k,j)$ 项有
$$
 \|Q_k B_h R_j P\|_1
       \le C q^b
          \exp\!\left(-cN+C M-c M^{1-\tau}|k-j|^\tau\right)
                                      \mathcal E_j ,                \tag{8}
$$
$\mathcal E_j$ 是 (2) 右边的上盖。这里不能把 $K$ 的锐截断作用于 $B$ 的输入图。以下给出一个检验。实参数 $w\in[-1/2,1/2]$ 固定，令
$$
             T_w=\widehat h(k+w-K)R_j P .
$$
Fourier 正号与 (3) 相同。对 $T_w$ 及其一次 $w$ 导数，在 (2) 证明中用 $e^{t(z-j)}\varphi(z-j)\widehat h(k+w-z)$ 作图乘子。其逆变换乘 $e^{m|u|}$ 的一次范数由 $|\Im z|\le m+2$ 的两条水平边上的一次积分控制。高斯的二次衰减与 (7) 合用，给 (8) 中除 $q^b\mathcal E_j$ 外的因子。故 $E^m T_w$ 及一次导数的迹范数至多该因子乘 $C\mathcal E_j$。先对 $E^m T_w$ 作有界区间上的 Fourier 展开，可取稍大区间并乘在所需段为一的紧支窗。若需系数绝对可和，再用 (7) 的二阶导数，同一上盖保持。现在 $Q_k B_h R_j P$ 恰是将 $B T_w$ 最后按输出谱代入 $w=K-k$。实轴上由 (3) 的谱积分可直接验证，绝对可和的算子 Fourier 级数允许逐项代入，输出乘子范数至多一。得到 (8)。

求和时 $j<0$ 用原有指数降。$j\ge0$ 用
$$
   C n^{1/3}(1+j)^{2/3}
      \le C' n^{1/3}(1+k_+)^{2/3}
                 +\tfrac c2 M^{1-\tau}|j-k|^\tau+C'' M ,
$$
因 $n\le M$ 且 $\tau>2/3$。负 $k$ 的和保留 $|j-k|\ge |k|$，可以多乘 $1+|k|$。在正 $k$ 的和保留 $e^{-tk}$，用 $C' n^{1/3}k^{2/3}\le tk/2+C'''n/t^2$。所得总价至多 $C q^b e^{-cN+C M}$ 乘 (4) 对应的角度因子。先选 $K_0$ 足够大得 (4)。对每个固定平移磨光，$\sum_j R_jP$ 恢复输入时可取对称部分和再送极限。具体对固定光滑输入，$E^m$ 图上用 $K$ 的实群高斯分割部分和的 Cesàro 平均。其逆变换为 Fejér 核乘 $\check\varphi$，图中一致有界，且 $\check\varphi$ 在非零 $2\pi$ 整数倍消失，极限为恒等。已证的加权输出和绝对收敛，因此极限与 (3) 相同。

[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[split]: ../../20261211-ising-kac-fold/modular/split.md
[markov]: ../../20261211-tangent-uniqueness/box/markov.md
[shape]: ../../20261211-conformal-locality/radial/space.md#球壳条件独立
