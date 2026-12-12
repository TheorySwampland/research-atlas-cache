# 近端法向分解到两侧同时有荷的接触叶

本端 ising-09，Lacia。候选推导。接 01 端[比值停树 (1)–(2)][ratio]及[二次精度 (2)][cost]。同窗三次一致严格差保留为条件。本页用的是实际接触剂量下的叶，允许每份子窗随位置改变剂量。与[低剂量分解](ladder.md)相比，保留两场在同一枚叶的比值和该叶真正的磁荷导数，给出全变差及首根余量的显式上盖。不要求按支撑、总质量或最小尺度取紧列。

## 结论

取实际磁切线的正倍数 $Z,W$，二点根 $g=g_W\asymp g_Z$ 全尺度共同可比。假设非负有界紧支体窗上的 $F_Z\le F_W$、首根前 $J_Z\le J_W$ 及 $T_Z\le\gamma T_W$，$0<\gamma<1$。取固定 $1<\Theta_1<\Theta<\gamma^{-1/2}$，取 $s_0>0$ 充分小使 $e^{3s_0}<\Theta_1$。设 $F_W(f)\le1$，$\alpha$ 是[逐层分解 (1)](ladder.md#量词)的甲类或乙类，$\delta$ 为相应余量。

给定 $0<t<1/2$，$b=1-t$，并取
$$
             0<s\le s_0,\qquad e=\delta+t\le c_0 s
$$
其中 $c_0>0$ 充分小。给定任意 $0<d\le d_0$，$d_0$ 只依赖上述共同常数。可选有限组叶、权重 $p_i\ge0,\ \sum_i p_i=1$。每枚叶在一个最长边为 $r_i$、长宽比至多三的矩形内，有非空子窗 $u_i\le f$ 和两份实际源 $y_i,z_i$，满足
$$
 \boxed{\begin{gathered}
      z_i=b u_i,\qquad e^{-3s} z_i\le y_i\le e^{3s}z_i,\qquad
      F_Z(y_i),F_W(z_i)<1,\\
      q_i=J_Z(y_i),\qquad w_i=J_W(z_i),\qquad
      c d\le g(r_i)q_i\le C d,\qquad
      0\le\Theta w_i-q_i\le C d^2 q_i,\qquad q_i>\Theta_1 w_i .
 \end{gathered}}                                                    \tag{1}
$$
叶来自不同试验的凸组合，不要求这些矩形互不相交。每枚叶还保留全部比例删减的比较
$$
              J_Z(a y_i)\le\Theta J_W(a z_i)
                                \qquad(0\le a(x)\le1).
$$
定义概率和对数导数
$$
    \xi_i(h)=\frac{DJ_Z(y_i)[h y_i]}{DJ_Z(y_i)[y_i]},\qquad
                     A_i=\frac{DJ_Z(y_i)[y_i]}{q_i}.
$$
写 $\beta=\alpha/\alpha(1)$。则
$$
 \boxed{\begin{aligned}
   &\left\|\beta-\sum_i p_i\xi_i\right\|_{\rm TV}
        +\frac{\log\Theta_1}{s}\sum_i p_i A_i^{-1}
      \le
      \begin{cases}
                C e/s,&\text{甲类},\\
                C(e/s+s),&\text{乙类},
      \end{cases}\\
   &\sum_i p_i(1-F_Z(y_i))\le
      \begin{cases}
                C e,&\text{甲类},\\
                C(e+s^2),&\text{乙类}.
      \end{cases}
 \end{aligned}}                                                     \tag{2}
$$
特别 $s=\sqrt e$ 时，两类均以 $O(\sqrt e)$ 的全变差误差得到一批叶，$Z$ 侧**实际源**的平均首根余量仅为 $O(e)$。可令 $d\downarrow0$ 任意快。$z_i$ 的余量由下文 (4)–(5) 和 $F_Z\le F_W$ 直接得 $O(s)$，这里没有给出 $O(e)$ 上盖。

## 方向决定一次接触

任取实可测方向 $|H|\le1$。为简记令 $m=\beta(H)$。甲类置
$$
          c_*=\frac1s\log\int e^{s H}\,d\beta
                         +\frac1s\log(b\alpha(1)).
$$
乙类置 $c_*=m-C_0(e/s+s)$，取 $C_0$ 充分大。按顺序先定 $C_0$，再缩小 $s_0,c_0$，两类都有 $-2<c_*\le1$。任取 $-2<c<c_*$，置
$$
         V=b e^{s(H-c)},\qquad
               q(u)=J_Z(Vu),\qquad w(u)=J_W(bu).
$$
则
$$
                            F_Z(Vf)>1 .                            \tag{3}
$$
甲类用 $\alpha(V)$ 即得。乙类记 $\lambda=\lambda_{j,Z}(f)$，$a=(1+H)/2$。对 $a f,(1-a)f$ 用 01 端[两窗矩阵 (5)][block]。逐点有
$$
           V/b\ge 1+s(H-c)=p+2s a,\qquad p=1-s(1+c)>0 .
$$
在趋向第 $j$ 根的特征向量上，第一块投影范数平方趋于 $\alpha(a)$，由[任意排名方向 (4)][label]的同一传递。用两块剂量 $p+2s,p$ 的负二分之一次方乘该向量作 Rayleigh 商，得
$$
     F_Z(Vf)\ge
       b\lambda\left(\frac{\alpha(a)}{p+2s}
                     +\frac{1-\alpha(a)}p\right)^{-1}
         \ge b\lambda\left(1+s(m-c)-C s^2\right).
$$
用 $\lambda\ge1-\delta$ 得 (3)。这里只用了两窗行列式表示。

由 (3)，在全部子窗同时提高剂量至比值的首次接触，可取 $h\le f$ 使 $F_Z(Vh)<1$，
$$
          q(h)=\Theta w(h)>0,\qquad
                      q(u)\le\Theta w(u)\quad(0\le u\le h).
$$
与[首次接触 (5)][stop]相同，零窗附近用 $V/b\le e^{3s_0}<\Theta_1$ 和逐试验有界密度的方差上盖。若先趋近首根，则 $J_Z$ 发散，另一侧因 $F_W(bf)<1$ 有上盖。乘固定 $V$ 保持弱星收敛，限制与乘法交换。

固定保留比例，例如一半。用[二次精度 (2)][cost]取得至少一枚叶 $u=h\mathbf1_D$，令 $y=Vu,\ z=bu$。缩小 $d_0$ 使 $\Theta/(1+C d_0^2)>\Theta_1$，即得 (1)。该处允许 $V/b$ 依位置变化，理由如下。

* 切面与壁费均在实际源 $Vh$ 上读，限制、删去薄条和另取子窗都与乘 $V$ 交换。在 $W$ 侧内核所需的真实删减源，用该内核 $b h$ 调低剂量取得。三次序仍在同一代理窗上使用。
* [比值稿 (3)–(7)][ratio]与[二次精度 (1)、(3)–(4)][cost]只用两份源各自的首根前性及限制后的荷比。舍弃微尺度截断叶只需 $q(u)/w(u)$ 在支撑直径趋零时统一低于 $\Theta_1$。对每份固定试验，这由 $V/b\le e^{3s_0}<\Theta_1$、方差上盖及单腿分式得到。固定树的格传递使用格胞方向 $Vh,b h$，无须 $V$ 光滑。

若仅采用[比值停树 (2)][ratio]而不用[二次精度][cost]，仍可在 (1) 去掉 $C d^2q_i$ 上盖而保留 $\Theta_1 w_i<q_i\le\Theta w_i$，以下推导不变。

## 读出叶上的方向

对这枚叶考察 $0\le l\le s$ 上的
$$
                     P(l)=\log J_Z(e^{l(H-c)}z).
$$
首尾都在首根前，中间点逐点受两端算术插值上盖。正系数和 Hölder 给 $P$ 凸，因每个齐次项对标签的积分是正指数和。也可先取简单函数 $H$，在固定试验的余量下用有界逼近。记 $A,\xi$ 为这枚叶的读数，则
$$
      s A(\xi(H)-c)=sP'(s)
           \ge P(s)-P(0)
           \ge \log(q(u)/w(u))>\log\Theta_1 .                      \tag{4}
$$
最后一步用 $J_Z(z)\le J_W(z)$。特别 $A\ge(\log\Theta_1)/(3s)$。单腿分式还给
$$
        A\le\frac{1+F_Z(y)^2}{1-F_Z(y)^2}
          \le\frac{1}{1-F_Z(y)} .
                                                                    \tag{5}
$$
第二步因 $F_Z(y)^2\le F_Z(y)$。令 $c\uparrow c_*$，所以对全部满足 (1) 及其删减比较的接触叶，
$$
    \sup_i\left(\xi_i(H)-\frac{\log\Theta_1}{s A_i}\right)
        \ge c_*\ge
        \begin{cases}
          \beta(H)-C e/s,&\text{甲类},\\
          \beta(H)-C(e/s+s),&\text{乙类}.
        \end{cases}                                                 \tag{6}
$$
上确界允许所有上述 $H,c$ 给出的叶。第一种情形的中间式还保留对数矩母函数，末步只用了 Jensen。

## 同一批权重

在 $L^1(f)\times\mathbb R$ 中取点 $(\xi_i,\log\Theta_1/(s A_i))$ 的有限凸包，第一坐标用相对于 $f$ 的密度。取其到 $(\beta,0)$ 的距离，范数为两项范数之和。由分离定理，距离是对 $|H|\le1,\ |r|\le1$ 取
$$
        \beta(H)-\sup_i \big(\xi_i(H)+ r\log\Theta_1/(s A_i)\big)
$$
的上确界。第二坐标为正，故只需 $r=-1$，再用 (6)。取达到任意近似精度的有限凸组合，给出 (2) 第一行。第二行由 (5)。没有把逐方向挑选的叶当成一枚同时对所有方向最优的叶。

## 局部限制

每一枚叶还有 $g(r_i)J_W(b f|_{D_i})\ge c d$，以及
$$
       g(r_i)|u_i|\ge c d t,\qquad
                          1-F_Z(u_i)\le C s .
$$
前者用 (1) 和大侧单腿正分式，后者由 (4)–(5) 及 $y_i\le e^{3s}u_i$。若 $d$ 固定，全部上述叶都具有两侧非平凡的归一荷，但不能用 $F_W(f)\le1$ 断言 $F_W(y_i)\le1$。实际 $Z$ 源可在某些位置高于原剂量。也没有给出每一叶中的原质量与 $\xi_i$ 有统一正重叠。以上均未得完整比较间隙。

[ratio]: ../../20261211-c4-01-dilation-order/terminal/ratio.md
[cost]: ../../20261211-c4-01-dilation-order/rank/cost.md
[block]: ../../20261211-c4-01-dilation-order/rank/block.md
[label]: ../../20261211-c4-01-dilation-order/walk/label.md
[stop]: ../../20261211-c4-01-dilation-order/terminal/stopping.md
