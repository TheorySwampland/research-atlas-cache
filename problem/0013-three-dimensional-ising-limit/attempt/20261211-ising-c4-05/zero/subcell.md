# 将许多近根传到更小的支撑盒

ising-05 · Lacia。候选条件证明。取[多根稿 (1)](many.md)的题定临界无限原格、$v\ge0$ 支于 $Q_{R/8}$、$F(v)<1$、$p=|v|$。用[任意壁 (1)、(10)](wall.md)、[虚角系数正性][delete]、01 [双窗矩阵 (1)–(2)][marker]和[单球质量 (3)][count]。本页只传递倒根计数，未传递[异常速度及磁权 (1)](weight.md)。

## 内缩

取 $2\le K\le R/10$，$r=R/K$，用边长 $r$ 的平移方格截开支撑，非空胞数至多 $C K^3$。写 $\lambda_j$ 为 $v$ 的正倒根非增表，$\theta_j$ 为各单胞限制 $v_C$ 的正倒根表合并后重新排序，均按重数补零。存在一份平移使
$$
             \sum_j(\lambda_j-\theta_j)^2\le C g_r p .               \tag{1}
$$
另给定 $1/2\le y<1$，若 $b=g_r J(yv)\le c$，同一平移还能满足
$$
 \boxed{\qquad
   \sum_j\big(\phi_y(\lambda_j)-\phi_y(\theta_j)\big)^2\le C b^2,
             \qquad \phi_y(t)=\frac{(1-y)t}{1-yt}.
 \qquad}                                                            \tag{2}
$$
小常数 $c$ 与上盖常数均不依赖 $K$、首根余量或谱重数。只为一个给定的 $y$ 选平移。

若 $\lambda_m\ge1-D$，则某枚直径至多 $r$ 的胞有至少 $c' m/K^3$ 枚正倒根满足
$$
            1-\lambda_j(v_C)\le D+C\sqrt{g_r p/m} .                  \tag{3}
$$
在 (2) 前提下若 $D\le 1-y$，还可把 (3) 右端换成
$$
                         D+C(1-y)b/\sqrt m .                        \tag{4}
$$
确实对前 $m$ 个指标，至少半数的个别误差至多为对应平方和上盖除以 $m$ 后开方的两倍。对 (4) 这些指标有 $\phi_y(\lambda_j)\ge1/4$，取 $c$ 小使 $\phi_y(\theta_j)\ge1/8$。由 $\phi_y^{-1}(u)=u/(1-y+yu)$，这个区间上的导数至多 $C(1-y)$。最后在所有保留的子谱项间按胞分组即可。

## 一张平移网格的两个费用

记 $P=-\log M$、$\Delta(t)=P(tv)-\sum_C P(t v_C)$。其 Taylor 系数非负，因为只留跨胞单项式。对均匀平移，两站异胞的概率至多 $C\min(1,|i-j|_\infty/r)$。由[单球质量][count]，$g_s v(Q_s(i))\lesssim1$。固定首站，按距离二幂分层，得到
$$
 E_{\rm 平移}\Delta''(0)
    \lesssim p\sum_{s\ge1\ {\rm 二幂}}g_s\min(1,s/r)
    \lesssim p g_r .                                                \tag{5}
$$
小尺度用磁上幂 $\beta<1$，大尺度用下幂 $\alpha>0$。

现取 $1/2\le y<1$。记 $S$ 为所有非空胞的格内壁的并。即使源落在壁上，给定 $S$ 后各内部仍独立。由平移下距切面小于 $s$ 的概率至多 $C s/r$ 及 $\beta<1$，
$$
      E_{\rm 平移} H_{yv}(S)
       = E_{\rm 平移}\sum_z g_{1\vee d(z,S)}\mu_{yv}(z)
                  \lesssim g_r J(yv)= b .
$$
同时选两项都不超过期望固定倍数的平移。各胞的 $H_{yv_C}(S)$ 之和不超过整份，因均分磁荷对限制单调。由[任意壁 (10)](wall.md)各归一消息与一的差上确界之和至多 $C b$，且每份差均居中。将消息相乘取零场平均，所有一次项消去，二次以上项由 $e^{Cb}-1-Cb$ 上盖。于是
$$
       e^{-\Delta(y)}=M(yv)/\prod_C M(yv_C)=1+O(b^2),\qquad
                            0\le\Delta(y)\lesssim b^2 .             \tag{6}
$$

## 正谱前缀与凸函数

一次二分 $u=A+B$ 时，用[双窗实现][marker]的自伴矩阵 $T$ 和对角块 $T_A,T_B$。以下只需在有限连通自由图的每一对非空窗使用该实现。不同二分不必共用同一表示。

对角压缩 $T\mapsto\operatorname{diag}(T_A,T_B)$ 为 $T$ 与变更第二块符号后的酉共轭之平均。由正谱前缀的变分式，二分后的正倒根并表被原表弱主序支配。有限次二分后仍有 $\sum_{j\le k}\theta_j\le\sum_{j\le k}\lambda_j$，因为并表前缀为各表前缀按长度分配的最大和。故任意非负递增凸函数 $f$、$f(0)=0$ 均保持这种前缀不等式，可先对 $(t-a)_+$ 验证。取 $a_j=\phi_y(\lambda_j), b_j=\phi_y(\theta_j)$，分部求和给 $\sum b_j(a_j-b_j)\ge0$，于是
$$
             \sum (a_j-b_j)^2\le\sum(a_j^2-b_j^2).
$$
对 $y\ge1/2$，令 $f_y(t)=-\log(1-y^2t^2)$。在 $0\le t\le1$ 有
$$
      (\phi_y^2)''(t)
          =\frac{2(1-y)^2(1+2yt)}{(1-yt)^4}
          \le\frac{6}{(1-yt)^2}\le24 f_y''(t).
$$
故 $24 f_y-\phi_y^2$ 亦递增凸，在零处值与导数均为零。再用前缀不等式及配分的正负根乘积，
$$
          \sum(a_j^2-b_j^2)\le24\sum_j[f_y(\lambda_j)-f_y(\theta_j)]
                                    =24\Delta(y).
$$
由 (6) 得 (2)。改用 $y=0$ 时 $\phi_0(t)=t$，平方和之差恰为 $\Delta''(0)/2$，由 (5) 得 (1)。无穷和中各倒根表平方可和。上述排序证明可先在有限连通自由图上完成，固定网格后以 $\Delta(y)$ 与 $\Delta''(0)$ 的收敛控制任何固定前缀，再取上确界。每个非零倒根的有限前缀传递由有限支撑的配分整函数紧开收敛和实根计数得到。

## 用于分离列

取[多根稿 (1)](many.md)的 $m=\lfloor N^\kappa\rfloor$ 与 $D=N^{-\xi}\min(g_Rp,1-y_*)$。因 $g_Rp\lesssim1$，对 $K=N^\delta$、$0<\delta<\kappa/3$ 及 $K\le R/10$，(3) 给半宽至多 $R/K$ 的子窗内至少常数倍 $N^{\kappa-3\delta}$ 枚根，倒根距一至多
$$
               D+C N^{-(\kappa-\beta\delta)/2}.
$$
若 $y_*\ge1/2$ 且 $g_rJ(y_*v)$ 小，可在 (4) 直接取 $y_*$。对固定 $K$ 可在[多根稿](many.md)中事先降低 $c_*$，$y_*<1/2$ 时则由 (3) 已有相对 $1-y_*$ 的幂余量。对增长的 $K$，退到某个满足门槛的较早 $y$ 时，(4) 只保留相对 $1-y$ 的余量，未控制其与 $1-y_*$ 的比值。也没有将异常根和子胞根逐枚对齐，不能据此声称某一子胞的外向权异常。

[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[marker]: ../../20261211-c4-01-dilation-order/polar/marker.md
[count]: ../../20261211-c4-01-dilation-order/rank/count.md
