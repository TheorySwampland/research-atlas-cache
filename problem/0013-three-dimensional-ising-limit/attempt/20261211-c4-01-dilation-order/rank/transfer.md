# 扣除局部根数后的有号输入

本端 ising-c4-01。候选。把 t13w 的[短距阵列 (5)][array]用于[全部排名的比较 (1)](count.md)。在共同的任意两个相邻极点之间都能取得序。即使全局比较仅在非负窗上假设，扣掉局部计数后，宏观有效窗可以有负值。本页只写三维体窗，沿用[有号相位][phase]及[远端严格 Rayleigh 界][remote]的条件。

## 记号和结论

$X,Y$ 为实际切线的正倍数。设
$$
       m(X,Y)=\sup_{f,n\ge1}\frac{\lambda_{n,X}(f)}
                                        {\lambda_{n,Y}(f)}=1,        \tag{1}
$$
其中 $f$ 遍取非负非零光滑紧支窗。只要 $\sup_r g_X(r)/g_Y(r)$ 有限即可换单位成 (1)。特别适用于同一场的任意固定空间倍率及其逆向。写 $D=m(Y,X)\ge1$，允许无穷大。在同一列 $l\downarrow0$ 上设
$$
     c_l=g_X(l),\qquad
     X_l=X(l\,\cdot)/c_l\to X_0,\qquad Y_l=Y(l\,\cdot)/c_l\to Y_0 ,
$$
两极限非零。用共同单位，故对同一场的两个固定倍率总能提取这样的子列。对任一 $Z$ 用
$$
  M_Z(w)=E e^{iZ(w)},\qquad H_Z(w)=\mathcal L_Z(\sin Z(w)),\qquad
  J_Z(w)=H_Z(w)/M_Z(w),\qquad
  k_Z(w)=\left\lfloor\frac{\arg(M_Z(w)+iH_Z(w))}{\pi}
                                            +\frac12\right\rfloor .
$$
磁荷规范 $\mathcal L_Z(Z(f))=\int f$，辐角从零连续提升。实窗只在 $M_Z\ne0$ 处读 $J_Z,k_Z$，$k$ 为[有号计数 (2)][phase]。非负窗上与[计数稿](count.md)在非根处一致。

取任意有限多枚非负非零光滑紧支小窗 $h_j$，只要同时非根且
$$
                   k_{X_0}(h_j)=k_{Y_0}(h_j)\qquad(\text{各 }j).  \tag{2}
$$
对于任意非负光滑紧支宏观窗 $v_j$，有
$$
   \boxed{\quad
      k_X\left(\sum_j J_{X_0}(h_j)v_j\right)
         \le k_Y\left(\sum_j J_{Y_0}(h_j)v_j\right).
        \quad}                                                     \tag{3}
$$
两边只要求最终实窗非根。还可在两边各加入同一非负光滑紧支窗。由此对每个满足 (2) 的 $h$，记 $a=J_{X_0}(h),\ b=J_{Y_0}(h)$，则
$$
   \boxed{\quad a\le b,\qquad b<0\ \Longrightarrow\
                         D<\infty,\quad a\le D b .\quad}            \tag{4}
$$
若确有 $b<0$，令 $\xi=a/b$，便有下列宏观有号比较，
$$
       k_X(u-\xi v)\le k_Y(u-v)\qquad(u,v\ge0) .                   \tag{5}
$$
可把 $\xi$ 换成全部这样的比值的下确界，仍只读非根处。式 (4) 首根之前是 t13w [短距稿 (3)][array]的对应结论。在后续区间可用反向全部排名的最优常数 $D$，所以对接近零的负 $b$ 仍无加性损失。

## 上半平面给出的计数

对非负非零光滑紧支 $v_j$，函数 $M_Z(\sum z_j v_j)$ 在所有 $\Im z_j>0$ 处有唯一规定的全纯对数，取 $z_j$ 全在正虚轴时为实。无零性用 Lee–Yang 与 Hurwitz，并可用正虚轴上的正值排除恒零。在实向量 $a$ 若 $M_Z(\sum a_j v_j)\ne0$，其边值满足
$$
          \Im\log M_Z\left(\sum a_j v_j\right)
                            =-\pi k_Z\left(\sum a_j v_j\right).    \tag{6}
$$
下面核对分支。先从格上有限图根的公式也可得出，现直接用[相位稿 (1)、(4)][phase]。令 $B=M_Z-i H_Z$。在开上半管内，
$$
                 B=M_Z(1-iJ_Z),\qquad \Re(1-iJ_Z)>0 .
$$
故 $\log B$ 取前一对数加上右半平面主对数，正虚轴上仍实。由[远端严格性][remote]，$B$ 在实点非零。沿实线段从原点连接到待查点，$\Im\log B$ 的边值正是 $-\arg(M_Z+iH_Z)$ 的提升，因为全段可从上侧一致趋近。最后从中扣掉 $1-iJ_Z$ 的主辐角，即得 (6)。

## 多类小窗的精确余数

对各非零 $v_j$，在一固定盒中选择带类型的中心 $x_{jk,l}$，两两距离至少 $c\,c_l^{-1/3}$，并有
$$
          \frac1{c_l}\sum_{k=1}^{N_{j,l}}\delta_{x_{jk,l}}
                                            \ \longrightarrow v_j(x)\,dx .
$$
做法同[短距稿][array]，选网格时按 $\sum_j v_j$ 的密度上界预留两倍位置，再在粗盒内对各类型分别取整。置
$$
              f_l(x)=\frac1{c_l}\sum_{j,k}l^{-3}
                                     h_j((x-x_{jk,l})/l)\ge0 .
$$
对 $Z=X,Y$，由该稿 (5) 有
$$
       \frac{M_Z(t f_l)}
                {\prod_j M_{Z_l}(t h_j)^{N_{j,l}}}
              \longrightarrow M_Z\left(\sum_j J_{Z_0}(t h_j)v_j\right).
                                                                    \tag{7}
$$
在各个小窗分母的极限非零的复紧集上一致。有限类型版只需在[子集估计 (4)][subset]中按各自类型保留条件投影系数，绝对值常数取有限类的最大值。各标记的近邻求和用合并网格一次做，固定阶极限再按类型应用乘积经验测度收敛。取得的是未对宏观角取绝对值的 (7)。

$t$ 在开上半平面时，$J_{Z_0}(t h_j)$ 的虚部严格正，在正虚轴时纯虚。故 (7) 在上半平面两边都有从正虚轴规定的全纯对数。若在 $t=1$ 的各个分母极限和右边都非零，取一条从 $i$ 到 $1$ 的路径，除末点外留在开上半平面。因路径上极限无零与一致收敛，沿路径的对数也一致收敛，起点只取实对数。左边对数是全窗对数减局部各项对数的和，不许按终点主值重新取支。由 (6) 对三处分别读虚部，得到整数的最终相等，
$$
       k_Z(f_l)-\sum_j N_{j,l}\, k_{Z_0}(h_j)
                        = k_Z\left(\sum_j J_{Z_0}(h_j)v_j\right).    \tag{8}
$$
其中 $k_{Z_l}(h_j)=k_{Z_0}(h_j)$ 在充分晚时逐类成立，由小窗非根和整函数局部一致收敛。这个精确等式不要求 $t\in(0,1)$ 的实段上没有局部极点。

## 比较

因 $f_l\ge0$，(1) 给 $k_X(f_l)\le k_Y(f_l)$。(8) 两式的局部项按 (2) 完全抵消，得 (3)。还可取一枚单位质量小窗 $h$，追加类型 $\epsilon h$ 与宏观窗 $u/\epsilon$，送 $\epsilon\downarrow0$，两边的追加量均趋于 $u$。非根处 $k$ 局部常值。

只取一种类型，若 $a>0$，则 $b>0$，否则将 $v$ 乘足够大使左边已有正计数，右边非正。用所有非负窗及其任意倍，(3) 给 $a\,m(X,Y)\le b$，由 (1) 得 $a\le b$。若 $b<0$，交换两边并用 $k_Z(-w)=-k_Z(w)$，得到 $a<0$ 及 $(-b)m(Y,X)\le-a$。其余情形显然。若 $b<0$，取宏观窗 $v/(-b)$ 并加入 $u$ 就是 (5)。

## 连续相位形式

设 $0<d\le e$，且 $e/d\le D$，允许 $D=\infty$。写 $\theta_{Z,d}(h)=\arg(M_Z(h)+i d H_Z(h))$，从零起连续提升。对每个非负 $h$，
$$
                         \theta_{X_0,d}(h)\le\theta_{Y_0,e}(h).    \tag{9}
$$
非根处先比较整数部分。由 (1) 及短距收敛，$k_{X_0}\le k_{Y_0}$。整数不同则严格，整数相等时只需比较 $\arctan(d a)$ 与 $\arctan(e b)$，由 (4) 得。根处用连续性。特别在一个共同正方向的同一排名有相同正根时，使 $d$ 及 $e$ 的比值分别等于一和任一 $1<e/d\le D$。两次相位都在该处取等，一次导数必相等。因为根处的相位导数为 $1/d$ 或 $1/e$ 乘严格正数，两次等式不可能同时成立。故
$$
        D>1\ \Longrightarrow\
        \lambda_{n,X_0}(h)<\lambda_{n,Y_0}(h)
                       \quad(h\ne0,\ h\ge0,\ n\ge1).              \tag{10}
$$
这里可观察**每个**固定排名，且对任何给定的非零正窗紧族有一致间隙。尚不能使这个间隙对任意形状、尺度、排名一致。因此 (10) 未与最优值 (1) 矛盾。若 $D=1$ 则 $X,Y$ 的全部正窗根相同，由[首根恢复][recover]或逐根乘积得到同律。

[array]: ../../20261211-scale-rigidity/zero/ultraviolet.md
[subset]: ../../20261211-scale-rigidity/zero/array.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
[remote]: ../../20261211-scale-rigidity/zero/remote.md
[recover]: ../../20261211-tangent-uniqueness/field/first-zero.md
