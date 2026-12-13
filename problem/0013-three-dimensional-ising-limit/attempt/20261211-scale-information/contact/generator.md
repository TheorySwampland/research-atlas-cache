# 局部首根位移等于去掉接地后的最大特征值

Lacia，ising-max-04（t180）。候选。接[厚环 (1)–(2)](annular.md)和 09 [局部等高面 (1)–(4)](../../20261211-ising-c4-09/projection/profile.md)（76ae8bb2）。[可加剂量 (1)](capacity.md)（f2c24132）保证坏点对 (1) 所给逐点上盖下，有固定 $c>0$ 使 $F(v+ca)<1$。下文只对厚环稿中支撑集中的情形。每行原格可很多，所有误差对格常值权一致。

## 叶上的可逆链

各场先分别处理，略下标。$\nu$ 是有源格上的共同概率。按[停留时间 (2)](occupation.md)（fd9fff46）给树的每枚叶各添 $o(1)I$ 对应的边长，$G$ 为新树的 Green 算子，$L=G^{-1}$，$k=L1$。在 $L^2(\nu)$ 写
$$
             H=L-\frac{k\otimes k}{\nu(k)},\qquad P_0=I-1\otimes1 .
$$
$H1=0$，非对角元非正，故 $-H$ 是无杀死的可逆生成元。消去常数即得
$$
 \langle y,Hy\rangle_\nu=\min_s\langle y-s,L(y-s)\rangle_\nu
         \ \ge\ \|G\|_{2\to2}^{-1}\|P_0 y\|_2^2,
 \qquad H^\dagger=P_0 G P_0 .                                     \tag{1}
$$
末式由 $HG=I-k\otimes1/\nu(k)$，$\dagger$ 在常数上取零。特别是零特征值单重，与其余谱间有统一正隙。概率只有一个原子时 $H=0$。

## 从恰根到最大特征值

$g$ 表示实格常值权，也表示乘法算子。取一致小的 $\delta>0$。当 $|g|\le\delta$，令 $t_F=t_F(g)$ 满足 $F(f+(g-t_F)a)=1$。有
$$
 \boxed{\quad
     t_F(g)=z(g)+o(1),\qquad z(g)=\lambda_{\max}(g-H).
       \quad}                                                       \tag{2}
$$
更精确地，令 $Y=(I-G(g-z))^{-1}1$。对**实际**恰根表 $\widehat f=f+(g-t_F)a$，
$$
 \boxed{\quad
    \sup_{|b|\le1}
       \left|\frac{D_{ba}F(\widehat f)}{D_a F(\widehat f)}
              -\frac{\nu(bY^2)}{\nu(Y^2)}\right|=o(1).
       \quad}                                                       \tag{3}
$$
该法向把 $a$ 固定，分母不改用随 $g$ 移动的全表。尤其它在扰动后的两场不必相同。

的确 $|z|\le\|g\|_\infty$，$L+z-g$ 正定。$H+z-g$ 奇异当且仅当 $\langle k,(L+z-g)^{-1}k\rangle=\nu(k)$，此时 $Y=(L+z-g)^{-1}k$ 是核向量，等式等价于
$$
    Q_G(g-z)=0,\qquad Q_G(b)=\langle1,b(I-Gb)^{-1}1\rangle_\nu .
$$
在共同小邻域上对 $z$ 的导数为 $-\|Y\|_2^2=-1+O(\delta)$。由[预解式 (1)](resolvent.md)（303270a3）、厚环稿和停留时间 (3)，
$$
          \frac{J(v+ba)-J(v)}{D_aJ(v)}=Q_G(b)+o(1)
                      \qquad (|b|\le 2\delta).
$$
在此 $c_U=1+o(1)$，故从磁荷测度换到法向测度时两端的常数向量只付 $o(1)$。于是 $t_J=z+o(1)$，再用 09 局部等高面 (1)。对 (3)，$t_F$ 是凸函数，由首根单位球的凸性和下闭性。它在方向 $b$ 的导数是 (3) 中首个比。$z$ 的同一方向导数是后一比，二阶导绝对值一致有界，因 (1) 及取小 $\delta$ 后其余特征值离开 $z$。在稍大的共同小邻域用正负差商夹住，即得 (3)。

## 是否比切向序更强

在厚环稿的两场设置，以下两式等价，$\delta$ 充分小且固定，
$$
 \begin{aligned}
   \sup_{|g|\le\delta}\{z_Z(g)-z_W(g)\}&=o(1),\\
   \sup_{|b|\le1}\langle P_0 b,(G_Z-G_W)P_0 b\rangle_\nu&=o(1).
 \end{aligned}                                                      \tag{4}
$$
上一式由 (2) 和真格最优性成立。由 (1) 或展开 $Q_G$，在 $g=\epsilon b$ 的二次项是 $\langle P_0 b,G P_0 b\rangle$，余项一致为 $O(\epsilon^3)$，故得下式。

反向令 $G_s=(1-s)G_Z+sG_W$。仍正定且在 $L^2,L^4$ 上一致有界。即使中途没有树表示，(1) 的配方与 $Q$ 恒等式仍成立。记其 $Y_s,z_s$，令 $w_s=(g-z_s)Y_s$，则 $\nu(w_s)=0$ 且
$$
             \frac{dz_s}{ds}
                    =\frac{\langle w_s,(G_W-G_Z)w_s\rangle}
                                {\|Y_s\|_2^2}.
$$
$Y_s$ 在 $L^4$ 一致有界，由小 $\delta$ 的 Neumann 级数。将 $w_s$ 截在固定大值再扣均值，$L^2$ 误差可任意小。用下式、送去截断并对 $s$ 积分即得上式。

以同一棵树取 $G_Z=\theta G_W$，$0<\theta<1$，两式均成立，$H_Z=\theta^{-1}H_W$。再对任一场增公共根边长，$H$ 连同 (2)–(3) 给出的极限读数完全不变。故小范围的整张首根位移曲面仍不足以分辨公共边长，也不逼两条链的运行速率相等。这里只是树模型的反测，未声称能由实际两切线实现。
