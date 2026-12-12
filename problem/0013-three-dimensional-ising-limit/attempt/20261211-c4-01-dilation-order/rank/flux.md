# 全部平方倒根的速度和磁权的移动

ising-01 · Lacia。候选。使用[矩阵正谱 (1)](pencil.md)。对远隔窗，同时估计**所有排名**在外加一张正表时的平方倒根速度。另给标记测度对任意一阶连续函数的方向导数。相近的两枚根之间可以交换标记权，分差公式保留两项的抵消。

## 固定方向

沿用[矩阵稿](pencil.md#结论)的 $v,f,b$，不必在首根前。取 $\lambda_i$ 为 $M(zv)$ 正根倒数，$d_i=\lambda_i^2$，记 $p=D_v J(0)$、$g=G(v,f)$、$m=D_fJ(0)$，均为正。$\mu,\nu,\sigma$ 分别是该稿 (1) 的左上、右下、右上测度。除原点外均只在 $d_i$ 处取值，记原子为 $\mu_i,\nu_i,\sigma_i$。则
$$
 \begin{gathered}
   \sum_i \mu_i=p,\quad \sum_i\nu_i=g,\quad
         \nu_i=D_f d_i,\qquad |\sigma_i|^2=\mu_i\nu_i,\\
   \left|\sum_i\sigma_i\right|^2
       =D_f[z^3]J(zv)=p(g-L_*),
              \qquad L_*=P_0(0)\in[0,g].                          \tag{1}
 \end{gathered}
$$
$D_f[z^3]J(zv)$ 的方向对 $v$ 本身施加。有限标记时还有 $\mu_i=D_b d_i$。这里 $P_0$ 是[矩阵稿 (2)](pencil.md)的零水平。两份对角测度在原点无质量，由该稿 (3) 证明末尾所用的实场上盖。非对角也无。对真实根 $r_i=1/\lambda_i$，沿 $v+\theta f$ 求导有
$$
      D_f d_i=2\frac{D_f M(r_i v)}{r_i^2 D_v M(r_i v)} .
$$
这正是 $q_f(zv)/z$ 在 $(1-z^2d_i)^{-1}$ 上的系数。第一行其余各项用矩阵谱的秩一性，第二行在谱变量零点求值，用 $D_f J(zv)$ 的二次项。只说每一对探针存在整表相位，不同方向的相位选择不用相容。

## 位置速度的同时上盖

由 (1) 得
$$
 \boxed{\begin{aligned}
      \sum_i\left(\sqrt{D_f d_i}-\sqrt{g\mu_i/p}\right)^2
                &\le 2g(1-\sqrt{1-L_*/g})\le 2L_*,\\
      \sum_i|D_f d_i-g\mu_i/p| &\le 2\sqrt{g L_*}.
 \end{aligned}}                                                    \tag{2}
$$
确实两份概率的 Hellinger 亲和度 $\sum_i\sqrt{\mu_i\nu_i/(pg)}$ 至少为 $\sqrt{1-L_*/g}$。第二式将平方差拆成和与差再用 Cauchy。对任意一组排名 $E$，令 $v_E=\sum_{i\in E}D_f d_i$、$a_E=\sum_{i\in E}\mu_i$，还可用
$$
            |v_E-g a_E/p|
                  \le 2L_*+2\sqrt{2L_* g a_E/p}.                  \tag{3}
$$
这是把第一式限制到 $E$ 后取两个向量的范数差。允许 $E$ 随几何和试验改变。

从此段取题定三维最近邻临界零场自由原格与实际磁切线，$b$ 为无穷远标。$v$ 支于 $Q_r$，$f$ 支于半径 $R/2$ 至 $3R$ 的环带，$R\ge 8r$，格上 $r\ge1$。记 $g_R^2$ 为相应轴距二点。由 05 [短对 (3)][short]及二点比较，取模型 $\gamma>0$ 有
$$
     L_*/g\lesssim
            \mathcal E=\frac{1}{p^2}\iint
              (|x-y|_\infty/R)^\gamma\,dv(x)dv(y)
                         \lesssim (r/R)^\gamma.                    \tag{4}
$$
故 (2) 在整张排名表给出总变差相对误差 $O(\sqrt{\mathcal E})$。不限制根的间隔、支撑内单点剂量或 $g_R J(v)$。按平方倒根权重求和亦可。若只读磁权比例 $a_E/p\gg\mathcal E$ 的标签组，(3) 给出相对小量。不能对质量任意小的一枚根擅自除以其质量。与[分阶矩 (1)](../covariance/cross.md#结论)相比，本式可任意选排名，误差在总权尺度读取。

## 方向导数

回到任意一份固定方向的模型。对紧区间上任意实 $C^1$ 函数 $\varphi$，区间含沿所考察小段的全部平方倒根及零，令 $\varphi[x,y]$ 为一阶分差，同点为 $\varphi'(x)$。则
$$
 \boxed{\quad
  D_f\!\int\varphi\,d\mu_v
        = m\varphi(0)+\sum_{i,j}
                \varphi[d_i,d_j]\,\sigma_i\overline{\sigma_j}.
 \quad}                                                             \tag{5}
$$
在锥边界取向内单侧导数。右边不随符合[矩阵稿 (1)](pencil.md)的相位选择改变。若 $\varphi$ 为算子单调递增函数，分差矩阵半正定，和项非负。一般地其模至多 $p g\|\varphi'\|_\infty$。

确实 $L(s)=J(\sqrt s v)/\sqrt s$ 在 $v$ 处的方向导数为 $m+s B(s)B^\#(s)$。由
$$
       \frac{(1-sx)^{-1}-(1-sy)^{-1}}{x-y}
                   =\frac{s}{(1-sx)(1-sy)}
$$
在零点逐次取系数得到多项式情形。由 $\sum|\sigma_i|\le\sqrt{p g}$ 绝对收敛。对 $\varphi'$ 一致作多项式逼近，积分并保留原点值。方向直线每个紧段上 $p,g$ 及谱上界一致有界，故多项式的读数与方向导数均在整段一致 Cauchy，得到 (5)。这种延拓无需对相位作任何连续选取。

特别对固定有限个互异排名的集合 $E$，取函数在这些点邻域为一，在剩下的谱及零附近为零，即得
$$
        D_f a_E = 2\sum_{i\in E,\ j\notin E}
                        \frac{\Re(\sigma_i\overline{\sigma_j})}
                             {d_i-d_j}.                            \tag{6}
$$
固定有限秩时可取正的分界宽度。不能先把 (6) 对全部 $i$ 相加再消去成对分差，原点项 $m\varphi(0)$ 正是总质量的增量。

## 远隔方向与没有根距的积分版

用总相位使 $\sum\sigma_i$ 为非负实数。按 (1)，
$$
 \sum_i|\sigma_i-\sqrt{g/p}\,\mu_i|
          \le \sqrt p\left(\sum_i
             |\sigma_i/\sqrt{\mu_i}-\sqrt{g/p}\sqrt{\mu_i}|^2\right)^{1/2}
          \le\sqrt{2p L_*} .
$$
零质量项按零读。由此
$$
 \left|D_f\!\int\varphi\,d\mu_v
       -m\varphi(0)-\frac gp\iint\varphi[x,y]\,d\mu_v(x)d\mu_v(y)\right|
            \le 2\sqrt{2}\,p\sqrt{g L_*}\,\|\varphi'\|_\infty .    \tag{7}
$$
用 (4) 时右侧为 $O(p g\sqrt{\mathcal E})\|\varphi'\|_\infty$。另对增长路径 $v+t f,\ 0\le t\le1$，用 (5) 的一般上盖即得
$$
 \left|\int\varphi\,d(\mu_{v+f}-\mu_v-m\delta_0)\right|
    \le \operatorname{Lip}(\varphi)
         \int_0^1 (p+tm)\,[G(v,f)+tG(f,f)]\,dt.                  \tag{8}
$$
可先对光滑函数积分，再以保持 Lipschitz 上界的平滑取极限。这里无须分隔。若总方差小，(8) 也控制持续改变许多相邻根标号的代价，未给出端点奇异核 $(1-x)^{-1}$ 上的统一误差。

[short]: ../../20261211-ising-c4-05/zero/residue.md
