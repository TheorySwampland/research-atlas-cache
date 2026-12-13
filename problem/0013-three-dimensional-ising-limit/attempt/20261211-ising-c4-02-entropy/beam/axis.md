# 光轴系数的远长度部分有无权二次积分

Lacia，ising-max-02。固定题定临界自由态的任意实际磁切线 $X$，$K_X(1)=1$。接[光线 (1)–(5)](line.md)（12b42e21）、[磁首项 (1)](../glancing/uniform.md)（2442d899）、[半图等号 (6)](record.md)（8096d81e）所用的低质量逼近、08 [真实剖面 (1)–(2)][profile]、[切口 (1)][cut]和 [楔模作用][wedge]。各自的上游按候选使用。规范 $2ab=M^2+k^2$，外测度 $db\,dk/b$，单磁点振幅为 $\Phi=J_X1$。取原点单位菱形内的翻号奇局域元 $A$，
$B_A=\max(\|A\Omega\|,\|A^*\Omega\|)$。以下结论也对两真空腿的图闭包成立。

## 长度窗

写 $Y=i\partial_k,\ d=(Y^2+\Lambda^2)^{1/2},\ D=(k^2+M^2)^{1/2}$，$\Lambda$ 为内部长度。$Z$ 是对偶奇磁代表，按 $\langle Z,\phi(M)\Phi\rangle=\phi(0)$ 取规范，对余弦时间紧支的偶 Schwartz 窗成立。取 $Y$ 表示中的常值波 $\mathcal Z=(2\pi)^{-1/2}Z$，使它在 $k$ 表示做零频求值。若 $\chi$ 是固定实光滑紧窗，零附近恒一，$\chi_L=\chi(d/L)$，则
$$
 \boxed{\qquad
   \|\chi_L\mathcal Z\|+\ L\|D\chi_L\mathcal Z\|
                      \ \le\ C L^\beta\qquad(L\ge1).
 \qquad}                                                            \tag{1}
$$
对固定倍率环窗亦同。第一项由 $Y$ 积分及 $\|\mathbf1_{\Lambda\le L}Z\|\lesssim 1/h_X(1/L)$，$h_X(r)=\sqrt{K_X(1/r)/r}$。第二项用 $D^2$ 的型恒等式。具体以 $u_\epsilon=E_{M\le\epsilon}\Phi/\|E_{M\le\epsilon}\Phi\|^2$ 代替 $Z$，在所用 $Y$ 窗先乘稍宽的紧平台。$u_\epsilon$ 在有限长度上强趋 $Z$，$\|M^2 u_\epsilon\|\le C\epsilon^{2-\delta_+}$；$D^2$ 直接打到平台的项与 $\chi_L$ 不相交。故两份正则化的差在 $D$ 图 Cauchy，极限的能量为 $|\partial_d\chi_L|^2$ 乘局部常值波模方的积分，因为 $\Gamma_{D^2}(d)=1$。这也是[逐中心稿 (6)](record.md)的单份版本。

## 两个相反的真空腿

在所选方向，用 $w(b)$ 表 $A\Omega$ 的 $b$ 截面。负半轴以平楔模共轭 $\mathfrak j$ 给
$w(-b)=(\mathfrak j A^*\Omega)(b)$，$b>0$。$\mathfrak j$ 保 $a,b,Y,\Lambda$ 的实谱，翻转 $k$，且磁标量的实波不变。$w$ 于 $db/|b|$ 的二次范数至多 $\sqrt2 B_A$。令
$$
        w_\pm(b)=e^{\mp i t D^2/(2b)}w(b)
$$
其中 $t>0$ 固定充分大。正轴分别是把原菱形沿 $u$ 移 $-t,t$，负轴由反酉性给同一写法。取 $c>0$ 小、$C>0$ 大，使正号菱形在切口 $v=c y^2-C$ 的右楔，负号菱形在相反切口 $v=-c y^2+C$ 的左楔。由 08 剖面稿与 Tomita，两份
$$
        e^{\mp ib(c d^2-C)} w_\pm(b)
$$
分别是关于 $b$ 的上、下半面全纯边值，径向 $db/|b|$ 二次上盖至多 $\sqrt2 B_A$。这里先将剖面共轭回平楔再取两岸，负岸的相位也由同一个实轴公式给出。理由是 $\mathfrak j$ 保二次荷，剖面酉和普通平移都保真空。只用平楔条带上推进为 $\log b$ 的平移，论证同光线稿 (4) 后，不投单磁空间。

故对支在 $cd^2-C\ge1$ 有界长度带内的任意 $z$，
$$
  u_\pm(b)=\langle z,w_\pm(b)\rangle
   \quad\Longrightarrow\quad
     \operatorname{supp}\check u_+\subset[1,\infty),\qquad
     \operatorname{supp}\check u_-\subset(-\infty,-1].               \tag{2}
$$
逆变换约定 $u(b)=\int e^{ibv}\check u(v)\,dv$。确实在相应半面乘回剖面相位，在测试窗内另可去掉 $e^{\pm ib}$ 后仍为收缩；以大、小半圆移线即得。可先按 $d$ 截面上的简单函数近似。近零有 $db/|b|$ 的二次界，故无额外零频分布。

## 分离和求和

若另有 $z\in\operatorname{Dom}D$，则
$$
  \sup_{b\ne0}|b|^{1/2}
        \|(e^{itD^2/(2b)}-1)z\|\le C_t\|Dz\| .
$$
于是 $u_+-u_-$ 在**无权** $L^2(\mathbb R,db)$ 内，范数至多 $C_t B_A\|Dz\|$。其逆 Fourier 变换是两份支撑分离的分布之差，故每份单独有同样上盖。再撤 $u$ 平移，
$$
      \boxed{\quad
         \|\langle z,w(b)\rangle\|_{L^2(db)}
                                  \le C B_A\|Dz\| .
         \quad}                                                     \tag{3}
$$
关键是撤平移前两份都有相同的测试向量。没有对不相交的相位先逐点取绝对值。

取 $\chi=1$ 于 $[0,1]$，支在 $[0,2]$。任意 $L\ge L_0$，$L_0$ 固定充分大，$(\chi_{2L}-\chi_L)\mathcal Z$ 可用 (3)，右侧 $O(L^{\beta-1} B_A)$。二幂求和给
$$
    \boxed{\quad
       \| f_A(b)-\langle\chi_L\mathcal Z,w(b)\rangle\|_{L^2(db)}
                                 \le C L^{\beta-1} B_A .
          \quad}                                                    \tag{4}
$$
核对和确实给光线稿的 $f_A$。先对固定紧支普通时间磨光后的元，$b$ 离零有限带内有[真长度任意阶尾](../vertex/massline.md#实定位给真实长度尾)。此处可沿同一横原点取相切大盘的棱平移后先做，或直接用该平移使 $Q=b d^2$ 取在磨光元的坐标。前一种情形须说明去掉 $u$ 平移不改求和。对完整 $\chi_L\mathcal Z$，由 (1) 和 (3) 前的平移估计，固定 $u$ 平移使配对改变至多 $C B_A L^{\beta-1}$ 于 $L^2(db)$，随 $L$ 趋无穷而消失。$v$ 平移只给标量相位。因此在有任意阶尾的坐标可按光线稿 (3) 将长度窗求和，所得与光向首项相同。末步用光线稿 (5) 后的图连续性，令紧时间核趋近单位。也可将 $A$ 沿时间作同一固定小段的近似单位，(3)–(4) 的常数只依共同定位，固定窗在任一正紧带按普通范数传递。负轴从伴随给出。于是 (4) 也适用于未磨光两腿。

[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[cut]: ../../20261211-ising-c4-08-even-spectrum/cut.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
