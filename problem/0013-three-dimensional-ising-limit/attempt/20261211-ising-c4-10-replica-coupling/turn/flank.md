# 两份制备在增长能带上相同

ising-max-10，Lacia。采用[移动切口 (1)–(6)](shore.md)（db362060）、[能带等距 (1)–(5)](isometry.md)（6b7f8eaf）和各自的实际切线与候选前提。参考 08 [逐积真空 (2)–(3) 的磨光步骤][pair]（bf2cbf95，Git blob e7d2b814）及 t16x [秩提升 (1)–(7)][rank]（580f2fbc）。本页只换一次真空腿，不做跨缝的几何延拓。

## 低能输入

沿用移动切口稿的 $N,D_0,\tau,U,V,F,\psi,w_0,z_N,Z_N$。$P_E$ 是 $U$ 普通物理能量至多 $E$ 的投影。存在两个共同常数 $0<\nu<1/10,\ c>0$，满足下列结论。要求
$$
             1\le \tau=N/D_0^2\le N^\nu .
$$
有两枚收缩 $C_+,C_-$，分别在
$$
     \{u>0,\ v<w_0\},\qquad
     \{u<0,\ v>-w_0\}
$$
的楔代数内，且
$$
 \boxed{\begin{aligned}
       \|C_\pm\Omega-Z_N\|+\|(1-C_\pm^*C_\pm)P_{N^\nu}\|
                               &\le C N^{-c},\\
                \|(C_+-C_-)P_{N^\nu}\|&\le C N^{-c}.
 \end{aligned}}                                                       \tag{1}
$$
系数 $C$ 可依固定测试，指数不依赖。第二行需要两岸在正轴完全相同。

对移动切口稿的 $A(f)$，加强该稿 (4) 为
$$
   \|[A(f)^* A(f)-\|A(f)\Omega\|^2]P_E\|
               \le C N^{-1/4}(1+\tau E)^m,\qquad E\ge1 .            \tag{2}
$$
确实给定 $U$ 能量至多 $E$，在变换后的坐标支在 $a\le C\tau E,\ b\le C E/N$。当两枚磁窗都按移动切口稿在 $a,N(b-b_0),D_0 k$ 的模板变量截在 $B$，两枚积的最终谱支在
$$
                a\le C(\tau E+B),\qquad b\le C(E+B)/N .
$$
于是只要 $\tau E+B\le c_* N$，可按原稿在能带等距 (3) 中取 $S=\sqrt N$，能量上端改成 $C(\tau E+B)$，幂取 $1/2$。两侧的投影一并包含输入及全部输出。按各 $s$ 上 $(q,l)$ 的二次范数及 $s$ 上的快降积分，得右侧的 $1+B$ 多项式版本。相邻二幂差有任意次额外 $B^{-1}$，可以求和。若 $\tau E+B>c_*N$，用实际能量图估计，涂抹的固定阶 Schwartz 半范数至多多付 $N$ 的共同幂，由 $\tau E+B$ 支付，仍可保留任意给定的模板快降。这给 (2)，$m$ 只依共同图界和等距稿中的固定幂。

对 $f=f_+,f_-,f_+-f_-$ 分别使用 (2)。末份真空腿**精确为零**，因为 $a\ge0$。故
$$
           \|(A(f_+)-A(f_-))P_E\|
                     \le C N^{-1/8}(1+\tau E)^{m/2}.
$$
取 $2\nu m<1/8$，$E=N^\nu$。按移动切口稿 (4) 后的真空腿逼近，用 $\|z_N\|$ 分别除前两枚场并把模截到一。由能带等距 (2) 的谱不等式，截断前后在 $P_E$ 上也只差负幂，两岸分别在所称楔内。若需紧支，可在 $|s|>N$ 和 $|s|<1/N$ 处光滑截断，所有固定阶误差在 Schwartz 范数任意次快降，按图界不影响 (1)。先对未截磁窗用真空差为零再作该替换。

## 一切平楔乘积

令 $\partial=\omega_{Z_N}-\omega$，固定 $v_0>w_0$ 及 $u_0>0$。任取右楔 $\{u<-u_0,\ v>v_0\}$ 中的收缩 $A$ 和左楔 $\{u>u_0,\ v<-v_0\}$ 中的收缩 $B$。则有
$$
                \boxed{\qquad |\partial(AB)|\le C N^{-c'} .\qquad} \tag{3}
$$
若两余量 $u_0,v_0-w_0$ 至少一，常数可统一，无须区域有界。

令 $B_t$ 为普通物理时间平移。在 $|t|<\delta$，$\delta$ 取两余量及一的最小值的固定小倍，$B_t$ 与 $A,C_-$ 都对易。故
$$
        \partial(A B_t)=\langle\Omega,(C_-^* A C_--A) B_t\Omega\rangle
                                                     +O(N^{-c}).
$$
右边主项的两算子精确对易，可交换后沿下半面延拓。上下两半面均有界，故实段中部的导数至多 $C/\delta$。按支在 $|t|\le N^{-\nu/2}$ 的固定光滑缩放概率核平均成 $B'$，得到
$$
          |\partial(AB)-\partial(AB')|
                        \le C(N^{-c}+\delta^{-1} N^{-\nu/2}).
$$
$B'\Omega$ 在 $P_{N^\nu}$ 外的尾任意次快降。因此分别以两侧制备 $Z_N$，有
$$
 \begin{aligned}
         \langle Z_N,A B' Z_N\rangle
             &=\langle C_+ A^*\Omega,C_- B'\Omega\rangle+O(N^{-c})\\
             &=\langle A^*\Omega,B'\Omega\rangle+O(N^{-c}).
 \end{aligned}
$$
第二步仅在右槽用 (1)。不要求左槽的能量图。以上证 (3)。单侧任意收缩的代价由 (1) 和对易直接得出。

## 两个宽度中心

用[逐段更新稿](curtain.md)（a0f56115）的 $d,L,a,\gamma,r,R,s,y_*,G,E$。若
$$
       \gamma\min(r,s)\ge C(1+w_0),\qquad
       L\le C_0 \log N,\qquad L\to\infty ,
$$
则对两翼的联合代数有
$$
              \boxed{\quad \|\partial\|\le C N^{-c''} .\quad}      \tag{4}
$$
第一式的 $C$ 取充分大。两侧可先留相应小倍的缓冲。$\gamma=L^{-a}$，$a<1$。

核实秩稿在这份几何的计费。以 $\mathbf z=(x,y)$，令
$$
 D(\mathbf z)=\min(r+|\mathbf z|,s+|\mathbf z-(0,y_*)|),
                   \qquad h(\mathbf z)=c_1\gamma D(\mathbf z).
$$
在右侧 $E$ 有 $x\ge c_2\gamma D(\mathbf z)$。在 $|y|\le r$ 因 $x\ge r$，在 $|y|>r$ 由 $x\ge\gamma H(y)/2$ 和 $D(\mathbf z)\le 2H(y)+x$。左侧同理。可选右侧的扩大集 $U_*=\{x>c_3\gamma D(\mathbf z),\ |\mathbf z|<3R\}$，$0<c_1\ll c_3\ll c_2$。秩稿的 $U_{40}$ 仍在 $x>c_4\gamma\min(r,s)$，故有单侧真空界，左片在其交换子。真面代数至物理楔可按 07 [平面加性 (1)][slice]取任意小的内菱形。

在秩稿 (3) 原样取到 $U_*$ 的距离函数及上述 $h$，上盖半径放宽为 $4R$。$40h$ 的 Lipschitz 常数小于一。按 $D(\mathbf z)\asymp b$ 分二幂档，共 $O(1+\log L)$ 档。每档落在两个半径 $O(b)$ 的盘的并内，$\partial U_*$ 在其中长度 $O(b)$，因为每个分支都是共同 Lipschitz 图或外方片的边。按秩稿侧壁计数，在高度 $|t|\lesssim \gamma b$ 需 $O(1/\gamma)$ 块。高度 $l\asymp |t|>\gamma b$ 时每档需 $O(1+b/l)$ 块，且侧壁上 $l\le C b$，因到 $U_*$ 的距离至多 $C b$ 于这两个盘内。后一点在 $b\ll R$ 用两个中心的纵坐标都在外框的严格内部，在 $b\gtrsim R$ 直接由整组几何给出。内侧各深度块及半壳同样计数，顶盖只需固定块数。故秩稿 (2)–(7) 的全部代价可取
$$
                      H_*\le C \gamma^{-1}(1+\log L).
$$
其分隔与相邻壳间距论证只用上述 Lipschitz 界、正宽和计数。特别 $U_*$ 可用固定几何上的有限折线或光滑片，开壳覆盖的定性常数不进入 $H_*$。按该稿 (1) 用 $k=1$，取秩为 $N$ 的小固定正次幂，乘积测试由 (3) 给出，$H_*=o(\log N)$。即得 (4)。这里没有对两个中心各做一次张量积展开。

[pair]: ../../20261211-ising-c4-08-even-spectrum/screen/pair.md
[rank]: ../../20261211-ising-kac-fold/modular/rank.md
[slice]: ../../20261211-ising-c4-07-radial-comparison/cone/slice.md
