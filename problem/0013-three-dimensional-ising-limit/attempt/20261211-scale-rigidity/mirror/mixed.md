# 余弦正锥对偶的最低符号与二阶下界

使用[多点插入](product.md)和与之相同的前提。本页取 $U$ 为实的局部中心化翻号偶二次读数，满足
$$
             E[U V]\ge0\qquad (V\in\mathcal C).
$$
例如取任意非负窗在首根上或之前的中心化余弦，由 [09 端锥正性 (4)](../../20261211-ising-c4-09/cosine/cone.md)成立。还可取任意局部二次连续且在 $\mathcal C$ 上非负的中心化翻号偶响应的 Riesz 代表。不要求代表与磁窗分离。

## 陈述

记 $\mathcal P,D,M$ 同[多点稿](product.md)，$A(f)=\cos X(f)/M(f)$。置
$$
     T(f)=E[U A(f)],\qquad \Gamma_f[p,q]=-D^2\log M(f)[p,q] .
$$
下文 $f\in\mathcal P$，$p,q$ 是 $D$ 内任意非负光滑紧支窗，允许重叠。方向导数在 $M\ne0$ 的局部解析域理解。由[首根余弦稿末节](span.md)及[虚源系数](../../20261211-conformal-locality/choice/magnetic/delete.md)，$T(f),DT(f)[p],\Gamma_f[p,q]\ge0$。有如下两个改进。

* 若 $U\ne0$，存在最小偶数 $n\ge2$ 使其与某一 $n$ 次磁窗积不正交。则
$$
            \boxed{\quad
     (-1)^{n/2}E\!\left[U\prod_{j=1}^n X(p_j)\right]\ge0
                          \quad(p_j\ge0).\quad}                    \tag{1}
$$
这里每一槽可独立选择。
* 任意阶数时均有
$$
            \boxed{\quad
   D^2 T(f)[p,q]\ \ge\
          -2\sqrt{\Gamma_f[p,q]\,DT(f)[p]\,DT(f)[q]} .
                         \quad}                                    \tag{2}
$$

这两项不要求逐个 Taylor 系数皆非负。若 $H$ 是[周期稿](cycle.md)的非零三次响应，还须另有一侧符号才可用本页。下文均为候选推导。

## 最低阶

存在性及有限性由磁多项式二次稠密。先设所有 $p_j$ 支撑分离，取多点稿中 $f=0,m=n$，各 $c_j$ 足够大。与 $U$ 配对低阶全消，恰余 (1)。任意光滑窗积可在二次范数中用**非负系数**的分离正窗积逼近。事实上对每槽用同一枚光滑单位分割乘回该槽，舍去不同槽支撑相交的格组，只丢掉落在任一碰撞对角带上的非负核。由 $2n$ 点 Wick 及各配对核可积性，二次误差趋零。得到 (1)。

## 分离处的二阶式

先设 $f,p,q$ 三者支撑两两分离。记
$$
     d_z=-D\log M(f)[\delta_z],\qquad
     K(z,w)=\Gamma_f[\delta_z,\delta_w] .
$$
只在与 $f$ 及彼此分开的紧集上使用。两者连续非负，来自分离点代表及正虚窗的删图系数。取支撑在小盒 $I,J$ 的两枚非负光滑概率窗 $p_I,q_J$，并取常数 $u,v>0$ 满足 $uv\ge\max_{I\times J} K$。在[多点稿 (1)](product.md)取
$$
           c_1=\max_I d+u,\qquad c_2=\max_J d+v .
$$
单槽条件显然。双槽条件除以 $M(f)$ 就是
$$
                  (c_1-d_z)(c_2-d_w)-K(z,w)\ge0.
$$
与 $U$ 配对后，记 $a=c_1-\int d p_I,\ b=c_2-\int d q_J,\ K_{IJ}=\Gamma_f[p_I,q_J]$，得到
$$
    D^2T(f)[p_I,q_J]+a\,DT(f)[q_J]+b\,DT(f)[p_I]
                              +(ab-K_{IJ})T(f)\ge0 .              \tag{3}
$$
这只是对归一余弦作两次求导。符号可由复表达式 $D_z(e^{iX(f)}/M(f))=(d_z+iX(z))e^{iX(f)}/M(f)$ 核对，第二次微分还会多一个正的 $K(z,w)$。

写 $p=\sum_I m_I p_I,\ q=\sum_J n_J q_J$ 为细网的光滑正分割，零质量的项略去。固定 $\lambda>0,\epsilon>0$，在每对小盒取
$$
  u=\lambda\sqrt{\max_{I\times J}K+\epsilon},\qquad
  v=\lambda^{-1}\sqrt{\max_{I\times J}K+\epsilon}.
$$
以 $m_I n_J$ 加总 (3)，用 $d,K$ 一致连续及一阶作用非负。网格趋细时，$a-u,b-v$ 一致趋零，$ab-K_{IJ}\to\epsilon$ 一致。因而得到
$$
 \begin{split}
 -D^2T(f)[p,q]\ \le\ &
     \lambda\int\!\!\int \sqrt{K+\epsilon}\,p(z)\,dz\,dT_1(w)\,q(w)\\
 &+\lambda^{-1}\int\!\!\int\sqrt{K+\epsilon}\,dT_1(z)\,p(z)\,q(w)\,dw
                  +\epsilon T(f)\int p\int q ,
 \end{split}                                                        \tag{4}
$$
其中 $T_1$ 是 $DT(f)$ 给出的正测度。为取得 (2)，还须允许每一对盒有**自己的** $\lambda$，不能在 (4) 只用一个全局最优值。

具体让 $\lambda=\lambda(z,w)$ 是任意严格正连续函数，在小盒取一代表值，仍有 (4)。这是两个正测度之间的 Hellinger 最小化。给共同支配测度，密度记作 $A,B$，则 $\inf_\lambda\int(\lambda A+\lambda^{-1}B)=2\int\sqrt{AB}$。只用正连续函数已够，先取截在 $[1/N,N]$ 的最优比 $\sqrt{B/A}$，零密度时按相应端点，再按两测度之和的一次范数作连续逼近，保留同一截断区间，最后令 $N\to\infty$。右边两项共同的绝对连续部分给
$$
    2\iint\sqrt{K(z,w)+\epsilon}\sqrt{t_1(z)t_1(w)}
                                           p(z)q(w)\,dz\,dw,
$$
$t_1$ 是 $T_1$ 对体积的绝对连续密度。奇异部分不贡献，因为第一项的奇异部分只在第二坐标零测集上，第二项的只在第一坐标零测集上。由 Cauchy，这至多为
$$
              2\sqrt{\big(\Gamma_f[p,q]+\epsilon\int p\int q\big)
                                           DT(f)[p]DT(f)[q]}.
$$
令 $\epsilon\downarrow0$，得分离处的 (2)。也可在 (3) 的每一有限表先加正细小量再逐项优化，但要先固定表的比值函数，避免乘上一致连续模的倒数。

## 允许碰撞

先在 $p,q$ 上用边长 $r$ 的光滑非负分割，记子窗为 $p_i,q_j$，不作概率归一。只保留支撑互离的两小盒，令 $f_{ij}$ 为 $f$ 在两小盒附近光滑挖孔所得的非负窗，挖去的区域只在两枚半径 $C r$ 的球内。写 $s(h)=\|X(h)\|_2$，取[滑动上幂](../../20261211-tangent-uniqueness/rigidity/upper.md)中的 $\gamma<3/4$。有
$$
       s(p_i)+s(q_j)+s(f-f_{ij})\le C r^{3-\gamma}.
$$
$M(u f_{ij})$ 在 $0\le u\le1$ 上仍有统一正下界。对 (2) 的三种导数，改动背景所付误差在一阶时至多 $C_U s(f-f_{ij})s(p_i)$，二阶时至多 $C_U s(f-f_{ij})s(p_i)s(q_j)$，直接对商逐项相减并用 Wick 及 $U$ 的二次上盖。导数本身有去掉 $s(f-f_{ij})$ 的对应上盖。

逐项用分离情形并相加。左边二阶导数的总背景误差为 $O(r^{3-3\gamma})$，忽略的相交盒对只有 $O(r^{-3})$ 个，总费用 $O(r^{3-2\gamma})$。右边先作离散 Cauchy，
$$
  2\sqrt{\sum_{ij}\Gamma_{f_{ij}}[p_i,q_j]}\,
    \sqrt{\sum_{ij}DT(f_{ij})[p_i]DT(f_{ij})[q_j]} .
$$
两个和各自的背景误差及缺失项仍分别受上述两种趋零幂控制。还原全部项及共同背景即得 (2)。

## 沿正射线

设 $f$ 非负非零，$s\mapsto sf$ 保持在 $\mathcal P$ 内。由 (2)，
$$
   \exp\left(2\int_0^s\sqrt{-\partial_t^2\log M(tf)}\,dt\right)
                             \partial_s T(sf)
$$
非减。若最低阶系数在 $f$ 上非零，则该方向导数在整个首根前的正半轴严格为正。若 $U$ 是某一非零[三次相容外响应](cycle.md)在球内的代表，且该响应对球内正窗首根余弦均非负，则每一枚非零非负 $f$ 都有此严格性。确实由[外点解析性](infinity.md)，最低阶的分离核实解析且不恒零，(1) 给其固定符号，故任意正区的同窗积分严格。

这里没有从首根前严格递增推出首根本身的严格插入。单极点分子可能在边界消去。对热泛函的严格插入，[严格热稿](../zero/strict.md)还用了逐槽的所有阶系数符号。
