# 同一根同时命中多站的最高次项

ising-05 · Lacia。有限图候选。使用 01 [双窗磁标的有限实现][marker]及所引双圆盘定理、t13t [带端双流根 (2)][del]。先取有限连通零场铁磁 Ising 图。$\Gamma_{ij}= -D_iD_j\log M$，$q_i=-D_i\log M$，$M(u)=E\exp(\mathrm i\sigma(u))$。$G$ 为零场二点。内窗 $v\ge0$ 非零，$F(v)<1$。设 $0\le y\le x\le1$，当前角 $xv$。另取非负非零端点表 $b$，可为一站乘正常数。置
$$
  J=q_b,\quad c=\Gamma_{bv},\qquad
  h_i=\Gamma_{bi},\quad \dot q_i=\Gamma_{vi}/c .
$$
均在 $xv$ 处读。令 $K$ 为 $b,v$ 带端双流的完整带端分量，按余图 $G-K$ 在当前角的配分平方加权后归一，记作 $\Pr_*$，如 01 [导数中转 (3)][inc]。记 $S$ 为与两端支撑分开的 $m$ 个不同站，$m\ge2$ 为偶数。写 $\lambda_j$ 为 $M(zv)$ 的第 $j$ 枚正根倒数，按重数递减，不足补零。

## 结论

给整数 $0\le k\le m-1$，置
$$
 \begin{aligned}
       u^2&=\frac1m\sum_{i\ne j\in S}G_{ij},&
       a&=\frac1m\sum_{i\in S} q_i(xv),\\
       b_y&=\frac1m\sum_{i\in S}q_i(yv)/y,&
       \delta&=1-x\lambda_{k+1},\qquad
       e=x b_y\left(1+\frac{x-y}{\delta}\right).
 \end{aligned}
$$
$y=0$ 时 $b_0=m^{-1}\sum_{i\in S}G_{iv}$，首和取有序对。存在绝对常数 $C$，与 $m,k$ 和图大小无关，使
$$
 \boxed{\quad
   \Pr_*\{S\subset K\}\le
       C^m(a+u)^{2k}(u+e)^{2(m-k-1)}
          \left[(a+u)^2+
             \left(\sum_{i\in S}h_i\right)
             \left(\sum_{i\in S}\dot q_i\right)\right].
 \quad}                                                             \tag{1}
$$
若 $k=0$，第一因子按一读。没有把 $h_i$ 和 $\dot q_i$ 分别取空间上确界；后者可按原始的时间积分。$u^2$ 内只付**不同站**的真空二点。若用自旋和的指数而保留同站二点，$u\ge1$，原格放大盒上所需的节省就失去。

## 从全命中到一份多项式

以 $t$ 为辅助实变量，定义
$$
   P(x,t)=E\left[e^{\mathrm i x\sigma(v)}
                        \prod_{j\in S}(1+\mathrm i t\sigma_j)\right],
   \qquad
   H(x,t)=-\mathrm i E\left[\sigma(b)e^{\mathrm i x\sigma(v)}
                        \prod_{j\in S}(1+\mathrm i t\sigma_j)\right].
$$
令 $W=P\partial_x H-H\partial_x P$。用
$1+\mathrm i t\sigma_j=\sqrt{1+t^2}\exp(\mathrm i\arctan(t)\sigma_j)$，
在普通删根平方中清除分母，
$$
   W(x,t)=\sum_K c_K^2(1+t^2)^{|S\cap K|}P_{G-K}(x,t)^2 .
$$
$c_K^2$ 为零场带端质量，已含端点权，余图忽略缺站。公式先在原点邻域成立，再按多项式恒等延拓。因为 $P_{G-K}$ 有实系数且次数至多 $m-|S\cap K|$，各记录的 $t^{2m}$ 系数均非负。全命中记录直接给 $c_K^2 M_{G-K}(xv)^2$。故
$$
           \Pr_*(S\subset K)
                  \le \frac{[t^{2m}] W(x,t)}{P(x,0)^2 c}.           \tag{2}
$$
这一处只测真实命中，没有加上余图磁化差平方。对 $S$ 内的格点不须作真空中心化。

## 外变量只用每站一次

保持 $t$ 的上述多项式，把内指数换成
$$
       \prod_{i:v_i>0}(1+\mathrm i x v_i\sigma_i/N)^N ,
                 \qquad N\text{ 为偶数}.
$$
此页 $N$ 仅用于固定有限图的逼近。所得 $P_N,H_N$ 按 [01 双圆盘最小实现][marker] 有
$$
 \begin{gathered}
   P_N=\det(1-\mathcal T D_{x,t}),\qquad
   J_N:=H_N/P_N=\binom{a_0}{b_0'}^* D_{x,t}
                          (1-\mathcal T D_{x,t})^{-1}\binom{a_0}{b_0'},\\
   \mathcal T=\begin{pmatrix}D&Q\\Q^*&E\end{pmatrix}
          =\mathcal T^*,\qquad D_{x,t}=\operatorname{diag}(xI,tI).
 \end{gathered}                                                      \tag{3}
$$
核对本次对次数的更动。两变量各因子的幂仍为正整数，开上半面时活动量的模不超过一，故 $P_N$ 无零且 $\Im J_N\ge0$。实轴上两个多项式仍分别为正因子乘原图配分与沿 $b$ 的负导数。由连通图严格法向没有共同实零点，故同 [01 有限逼近][marker] 得互素性。双次数为 $(N|\operatorname{supp}v|,m)$，最高交叉项在内站给自旋偶次，在外站给 $E\prod_{j\in S}\sigma_j>0$ 乘一枚非零实数。$H_N$ 同位置为零。Cayley 变换后的双次数用同稿中取小正标强的做法保住。故双圆盘酉实现的外块维数恰为 $m$。这也说明为何取偶数个不同站。

在 (3) 处对 $x,t$ 各取一次系数，及只取 $t^2$ 系数，因两份一次迹都为零，得
$$
       \operatorname{tr}E=0,\qquad
       \|E\|_{\rm HS}^2=\sum_{i\ne j\in S}G_{ij}=m u^2,\qquad
       \|Q\|_{\rm HS}^2=\sum_{i\in S}G_{iv}.
$$
$D$ 的正谱由 $P_N(\cdot,0)$ 的正倒根给出，负谱成对。取充分大 $N$，这些谱在 $[-1,1]$ 严格内部。下文矩阵均可随 $N$ 变化。置
$$
     R=(1-xD)^{-1},\quad X=xQ^* R Q,\quad C_x=E+X,\qquad
     w=b_0'+x Q^* R a_0 .
$$
Schur 消去给 $P_N(x,t)/P_N(x,0)=\det(1-t C_x)$。对 $J_N$ 求实方向导数，有
$$
 \begin{aligned}
 \partial_x J_N(x,t)&=\|R a_0+t R Q(1-t C_x)^{-1}w\|^2,\\
 \partial_t J_N(x,0)&=\|w\|^2,\qquad
             \partial_x J_N(x,0)=\|R a_0\|^2=:c_N .
 \end{aligned}                                                       \tag{4}
$$
确实对 $D_{x,t}$ 的微分作用于两侧互为伴随的预解之间。实 $t$ 先在零邻域使用。还有
$$
  \operatorname{tr} X=-\partial_t\log P_N(x,0),\qquad
         \|RQ\|_{\rm HS}^2=-\partial_x\partial_t\log P_N(x,0).
$$
其中 $\partial_t\log P_N(x,0)$ 指先求导再设 $t=0$。故 $N\to\infty$ 时，$c_N\to c$，$\operatorname{tr}X\to ma$，$\|w\|^2\to\sum h_i$，$\|RQ\|_{\rm HS}^2/c_N\to\sum\dot q_i$。所有极限都是配分与磁分子的固定阶导数极限。

把 (4) 乘 $\det(1-t C_x)^2$。得到的向量多项式的最高次项，略去共同符号，为
$$
            (\det C_x) R a_0-R Q\operatorname{adj}(C_x)w .
$$
伴随矩阵即使在 $C_x$ 奇异时也有定义。因而
$$
   \frac{[t^{2m}]\,(P_N\partial_x H_N-H_N\partial_xP_N)}
                              {P_N(x,0)^2 c_N}
       \le 2|\det C_x|^2+
           2\|\operatorname{adj}(C_x)\|_{\rm op}^2
                            \|w\|^2\frac{\|R Q\|_{\rm HS}^2}{c_N}.
                                                                    \tag{5}
$$

## 首段谱和其余奇异值

按 $D$ 的前 $k$ 个正模分出 $X=X_{\rm top}+X_{\rm rest}$，不足就全取正谱。第一项秩至多 $k$。记相应的 $\delta_N=1-x\lambda_{k+1,N}$。同[第二根 (2)](second.md)，在余谱上 $(1-yz)/(1-xz)\le1+(x-y)/\delta_N$，故
$$
    \operatorname{tr} X_{\rm rest}
         \le x\left(1+\frac{x-y}{\delta_N}\right)
                      \operatorname{tr} Q^*(1-yD)^{-1}Q
                   \ \longrightarrow\ m e .
$$
这里取的是上盖的极限，使用根数按重数局部稳定及 $-\partial_t\log P_N(y,0)/y$ 的收敛。$y=0$ 读 $\|Q\|_{\rm HS}^2$。对 $C_x$ 的奇异值 $s_1\ge\cdots\ge s_m$，由最佳秩 $k$ 逼近与 $\|E\|_1\le\sqrt m\|E\|_{\rm HS}$，
$$
        \sum_{i=1}^m s_i\le m u+\operatorname{tr}X,\qquad
        \sum_{i>k}s_i\le m u+\operatorname{tr} X_{\rm rest}.
$$
此处 $\|\cdot\|_1$ 表迹范数。在前 $k$ 项和随后 $m-k-1$ 项分别使用算术几何平均，空积读一；$ (m/j)^j\le e_{\rm nat}^{m/e_{\rm nat}}$ 对 $1\le j\le m$，$e_{\rm nat}=\exp(1)$。最后一项 $s_m\le m^{-1}\sum s_i$。于是
$$
   \begin{aligned}
    \limsup_N\|\operatorname{adj}(C_x)\|_{\rm op}
         &\le C^m (u+a)^k (u+e)^{m-k-1},\\
    \limsup_N|\det C_x|
         &\le C^m (u+a)^{k+1}(u+e)^{m-k-1}.
   \end{aligned}
$$
代入 (5)，固定图、固定 $m$ 令 $N\to\infty$，左边收敛至 (2) 的右边。得 (1)，指数常数不随 $m$ 改变。

还可取 $D$ 中任意至多 $k$ 枚正模作为首段。此时 $e$ 可换成余段 $\operatorname{tr}X_{\rm rest}/m$ 的上极限。正模简单时各项就是相应站表的平方倒根速度乘 $x/(2(1-xz))$，见 01 [方向导数 (1)][flux]。本组估计不要求在不同站表 $S$ 间同时选取相位或矩阵实现。

[marker]: ../../20261211-c4-01-dilation-order/polar/marker.md
[inc]: ../../20261211-c4-01-dilation-order/covariance/incidence.md
[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[flux]: ../../20261211-c4-01-dilation-order/rank/flux.md
