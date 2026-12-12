# 原格中心一枚自旋的平方根配对

Lacia，`ising-02`。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。使用[中心配对 (1)–(4)](middle.md)、[圆盘实矩阵与图逼近 (2)–(5)](../glide/disk.md)、[半壳条件分解 (3)](../glide/area.md)、t16w [单镜差 (1)](../../20261211-conformal-locality/fold/vector.md)及各自候选前提。以下在一枚原格盘上取正定平方根，零本征值的根为零。不用另一枚有高度的标记磁波。

## 有限矩阵及判据

取 $R$ 为正整数，$I_R=\{z\in\mathbb Z^2:|z|<R\}$ 在零层。矩阵指标 $a,a'$ 为盘内自旋图样。用[单盘稿的局部权](../glide/site.md#原格定义)
$$
        W_{aa'}=\mathbf1_{\{\sigma_{I_R}=a\}}
          \exp\big([J_0(a')-J_0(a)]/2+B_-(a')-B_-(a)\big),
               \qquad \rho_{aa'}=E W_{aa'} .
$$
$J_0(a)$ 是零层内触盘键在 Gibbs 指数中的和，$B_-(a)$ 是盘到负一层的竖键项，均以 $a$ 代入盘内。$\rho$ 实对称半正定、迹一。令 $M$ 为对角矩阵 $M_{aa}=a_0$，下标零表示圆心站。置 $g_R^2=G(Re_0)=E[\sigma_0\sigma_{Re_0}]$，
$$
  \Gamma_R=\frac{\operatorname{tr}(\sqrt\rho M\sqrt\rho M)}{g_R^2}
       =\frac1{g_R^2}\sum_{a,a'}a_0 a'_0\,|(\sqrt\rho)_{aa'}|^2 .
$$
第二式中的非负权本身构成一份概率，两份边际都是真实盘内律。第一式为平方范数除 $g_R^2$。在所列候选输入下，
$$
 \boxed{\qquad
    \text{完整 Comparator C}\quad\Longleftrightarrow\quad
                  \liminf_{R\to\infty}\Gamma_R\ge1 .
          \qquad}                                                 \tag{1}
$$
若 C 成立，$\Gamma_R\to1$。若 C 失败，则某条无穷列上 $\Gamma_R\le1-c$，$c>0$。尚未从原格取得 (1) 右边。这里矩阵指标仍遍历全部图样，未提出数值算法。

更具体地，在任一实现切线 $X$ 的格距列上，
$$
      \boxed{\qquad
       \limsup_R\Gamma_R\le \gamma(X)
               \le\exp\!\left(\int_0^\pi
                          \log K_X(2\sin\theta)\frac{d\theta}\pi\right).
            \qquad}                                               \tag{2}
$$
第二个不等号在任何非固定切线上均严格。第一步只用单侧图逼近。若该切线整场有尺度律，两个不等号均为等号，且沿所取列有极限。

## 盘中央读数与量子外部

任意实对角读数 $F$ 写作盘内函数，记
$$
       \mathcal N_R(F)=
              \|\rho^{1/4}F\rho^{1/4}\|_{\mathrm{HS}} .
$$
先证对 $|z|_\infty,|z'|_\infty\le c_0R$，$z,z'$ 两个面坐标之差均为偶数，有
$$
 \boxed{\quad
      \big\|\sqrt\rho\,(\sigma_z-\sigma_{z'})\sqrt\rho\big\|_1
                              \le C g_R\, |z-z'|_1/R .
       \quad}                                                     \tag{3}
$$
$1$ 范数指迹范数，$\sigma_z$ 在此为对角矩阵。$c_0>0$ 取充分小的共同常数。只需相距两格的情形，横纵依次走格点路求和。

用零层盘外记录 $c$，在 $L^2(\pi_C)$ 和盘内计数空间之间取真空矩阵 $T(a,c)=\sqrt{\pi(a\mid c)}$。有 $\rho=TT^*$，所以对每个 $F$，
$\|\sqrt\rho F\sqrt\rho\|_1=\|T^* F T\|_1$，用部分极分解即可。固定一枚最大范数半径 $\ell=\lfloor R/32\rfloor$ 的小盒，以原点为心。把盘内记录写成 $a=(m,f)$，$m$ 为半径 $2\ell$ 以内的面记录，其余为 $f$。取半径 $4\ell$ 的立方壳，腰在 $f$ 内，上下两份开半壳图样标为 $y,y'$，下半用反射识别。以下只需 $R$ 充分大。

由[半壳条件分解 (3)](../glide/area.md#一块额外记录的代价)及其证明，在固定 $m,f$ 时，盘外条件密度的平方根 $u_{m,f}\in L^2(\pi_C)$ 满足
$$
        u_{m,f}(c)\,k_{m,c;f}(y)
                     =\ell_{m,f}(y)\,z_{f,y}(c),\qquad
        u_{m,f}=\sum_y \ell_{m,f}(y)z_{f,y}.
$$
这里 $k$ 是给定整层的上壳条件概率，$\ell_{m,f}(y)$ 是给定 $m,f$ 的同图样双壳事件概率平方根，$z_{f,y}$ 是给定 $f$ 与双壳同图样 $y$ 时的外部条件密度平方根。后者不依赖 $m$，非负、范数一。对任意两个图样，有
$$
  \Pr(y,y'\mid m,f)
           =\ell_{m,f}(y)\ell_{m,f}(y')
                           \langle z_{f,y'},z_{f,y}\rangle,\qquad
                  \langle z_{f,y'},z_{f,y}\rangle\ge c>0 .
$$
首式对同一 $c$ 乘两份因子式后积分，用给定整层后的上下独立。次式由 t13s [实背景交叉比](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)应用于两半壳的并与盘外，距离及壳宽都按 $R$ 计，已知 $f$ 当作实背景。外部无穷时按有限子集和鞅收敛。两份密度对给定 $f$ 的外部真律均有共同正下界，故得内积下盖。

在 $T^*FT$ 的展开中先合并 $m$，对只读 $m$ 的 $F$ 得
$$
  T^*FT=\sum_{f,y,y'}\Pr(f,y,y')
       \frac{E[F\mid f,y,y']}{\langle z_{f,y'},z_{f,y}\rangle}
                       |z_{f,y}\rangle\langle z_{f,y'}| .
                                                                    \tag{4}
$$
每份秩一项的迹范数为一。对相距两格的差，取过中点的坐标站镜。单镜奇版本的[任意图样估计 (1)](../../20261211-conformal-locality/fold/vector.md)在内径一、外径 $cR$ 上给
$|E[F\mid f,y,y']|\le C g_R/R$。确实 $f,y,y'$ 全都远离该中点，$c_0$ 可相应选小，外部事件直接取这些图样的指标，不另乘图样数。代入 (4) 即得 (3)。同法对 $\sigma_z$ 自身使用普通单臂上盖可得 $C g_R$，但直接把该界乘 $\|\sigma_z\|_\infty$ 尚达不到 $g_R^2$。

## 从一枚自旋到面窗

选[中心配对稿](middle.md)的 $\chi$ 在原点附近严格正。在偶子格 $2\mathbb Z^2$ 上置
$$
    A_h=\frac{\sum_z\chi(z/h)\sigma_z}{\sum_z\chi(z/h)}
                           \qquad(1\le h\le c_0 R).
$$
取 $\chi$ 的支撑在开单位盘，则 $A_1=\sigma_0$。对 $h\le k\le2h,\ k\le c_0R$，令 $F=A_h-A_k$。在 (3) 上按两份概率权平均，
$$
      \|\sqrt\rho F\sqrt\rho\|_1\le C g_R h/R .
$$
由共同滑动幂和 Wick 矩上盖，
$$
      \|F\|_{L^2(\pi)}\le C g_h,\qquad
        \|F\mathbf1_{\{|F|>L g_h\}}\|_{L^2(\pi)}
                      \le C g_h e^{-cL^2}\quad(L\ge1).
$$
此处 $g_h$ 用整数部分。确实两份平均的权各至多 $C h^{-2}$，距离至多 $4h$，按二幂距离求和用 $2\beta<2$，含对角项。全部偶矩以绝对权的二点配对和上盖，求指数矩即可。所用共同滑动幂及两点估计同 t13s [严格磁上幂](../../20261211-tangent-uniqueness/rigidity/upper.md)和 t16w 单镜稿。

在 $\mathcal N_R(F)^2=\operatorname{tr}(F\sqrt\rho F\sqrt\rho)$ 的首槽取 $|F|\le Lg_h$。该部分用迹范数，余下用两次 Hilbert–Schmidt 范数，故
$$
       \mathcal N_R(F)^2
            \le C L g_h g_R h/R+C g_h^2 e^{-cL^2}.
$$
取 $L=C_1\sqrt{1+\log(R/h)}$，$C_1$ 足够大，得
$$
 \frac{\mathcal N_R(F)}{g_R}
        \le C (h/R)^{(1-\beta)/2}(1+\log(R/h))^{1/4} .
$$
对 $1,2,4,\ldots$ 及最后一个不超过一倍宽的间隔望远镜，$\mathcal N_R$ 是半范数，故
$$
 \boxed{\qquad
       \frac{\mathcal N_R(\sigma_0-A_{\epsilon R})}{g_R}
                \le C\epsilon^{(1-\beta)/2}
                         (1+|\log\epsilon|)^{1/4},
       \qquad R^{-1}\le\epsilon\le c_0 .
         \qquad}                                                  \tag{5}
$$
并有 $\sup_R\Gamma_R<\infty$，只须将 $\epsilon$ 固定在一处，用
$\mathcal N_R(A)\le\|A\|_{L^2(\pi)}$ 对固定宽的平均估计。整个去窗不用格上未归一磁点的模谱尾。

## 固定面窗的图极限

固定 $\epsilon>0$ 充分小，在任一实现 $X$ 的整数列上令 $v_R=A_{\epsilon R}/g_R$。按[原格圆盘图的两侧逼近](../glide/disk.md#原格图的两侧逼近)中共同面柱的意义，$v_R\to v_\epsilon$ 强。普通格窗用该稿的面投影上游及 Wick 尾部截断。偶子格版本与全格窗在二次范数中相差 $o(1)$，理由是相距至少 $\delta R$ 的两点在连续极限离对角紧集上一致趋于同一核，两份 Riemann 和的权都趋于 $f_\epsilon(x)d^2x$。相距小于 $\delta R$ 的部分用距离分带，代价 $C_\epsilon\delta^{2-2\beta}$，先取格极限再令 $\delta\downarrow0$。混合配对也同样成立。

把原格圆盘图及连续盘图的两槽范数改为
$\|(x,\bar y)\|_c^2=\|x\|^2+c\|y\|^2$，记相应投影在 $(v,0)$ 上的模平方为 $P_c(v)$。写
$$
     D_c(v)=\|v\|^2-P_c(v).
$$
对格上任何实对角 $A$，取 $v=A\Omega$，有
$$
       \mathcal N_R(A)^2=\frac1\pi\int_0^\infty
                               c^{-3/2}D_c(v)\,dc,\qquad
       0\le D_c(v)\le\min(1,c)\|v\|^2 .                            \tag{6}
$$
事实上在 $T$ 的 Schmidt 基中，设非零奇异值为 $s_j$，$v_{ij}=A_{ij}s_j$，右边没有零谱列。此时 $D_c$ 对 $|v_{ij}|^2$ 的权为 $c s_i^2/(s_j^2+c s_i^2)$，$s_i=0$ 时为零。按 (6) 积分给 $s_i/s_j$，总和正是 $\mathcal N_R(A)^2$。上盖用闭图中已有 $(v,\bar v)$。连续盘上同一公式的左边是 $\|\Delta^{1/4}v\|^2$，由模算子谱积分，仍有同一上盖。

在每个固定 $c$，盘图的强逼近给格 $P_c(v_R)$ 的下极限至少为连续 $P_c(v_\epsilon)$。所以按 (6) 的上盖和上极限积分不等式，
$$
           \limsup_R\frac{\mathcal N_R(A_{\epsilon R})^2}{g_R^2}
                           \le\|\Delta^{1/4}v_\epsilon\|^2 .
$$
若 $X$ 固定，按[盘图在固定切线的反向](../glide/hemisphere.md#固定切线的反向)，图有界列的弱极限也都在单位盘图中。等价加权范数不改变两份逼近，故每个 $c$ 有等号和极限，(6) 给相同结论。送 $\epsilon\downarrow0$，用 (5) 与[连续中心配对 (2)–(3)](middle.md#中线上的向量)得到 (2)。

若 $\liminf_R\Gamma_R\ge1$，每枚实际切线由某个整数列实现，故 (2) 给 $\gamma(X)\ge1$，由中心配对稿 (4) 和原格端点平衡得到完整 C。反向在唯一固定切线上沿任意列使用 (2) 的等号即可。这里使用[实格距换元](../../20261211-tangent-uniqueness/transport/mesh.md)及同题[排除固定点间慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)的上游，结论涵盖题面的场律、混合矩、非零和任意确定正归一化的非零弱切线比较。

主要版本为原格盘矩阵 `219530b60449`、半壳分解 `6c0fa7a2e516`、单镜差 `0d015d1df48f`、实背景交叉比 `2cfa8cc5bc79`、上半圆轨道 `ac3f78e9f1f9`。原格中尚无 (1) 所需的单侧比较。
