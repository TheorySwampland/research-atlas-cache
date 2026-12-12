# 非共线三点的三个严格系数与二元方程的总权

Lacia，`ising-trace`。使用 `t16y` [四颜色正性与几何后果][pos]、[单磁荷 (2)–(3)][charge]（`a3b2ec4a`）、[同位分离 (1)–(2)][split]及相应候选前提。不要求伸缩律。末节用[二元方程](bit.md)的定标。

## 三个严格符号

在任一实际切线上，$0,y,z$ 不共线，置
$$
   \langle T_{ij}(0)X(y)X(z)\rangle
       =d\,\delta_{ij}-A y_i y_j-B z_i z_j
                              +C(y_i z_j+z_i y_j) .
$$
无迹部分不改变 $A,B,C$。则
$$
              \boxed{\qquad A>0,\quad B>0,\quad C>0 .\qquad}        \tag{1}
$$
每项在固定非退化几何的紧集有共同正下界，取 $K_X(1)=1$。该结论不比较 $C^2$ 与 $AB$。

记 $T=T_{12}(0)$。按[几何后果][pos]，令 $z$ 在第三轴，$y_1,y_2>0$，则 $A y_1y_2=\langle T Z_{11}(y)Z_{00}(z)\rangle$。给定任何非退化 Gram 矩阵都能如此实现。另取 $y=(a,0,l), z=(0,b,l')$，$a,b>0$，也可实现同一 Gram 矩阵。具体对两点长度归一后令 $|l|=|l'|=\sqrt{|\cos\theta|}$，乘积取 $\cos\theta$，再分别恢复长度。则 $C ab=\langle T Z_{10}(y)Z_{01}(z)\rangle$。两种构形中两标的镜轨道都不同。

设其中一项为零，简记为 $\langle T Z_\chi(y) Z_\eta(z)\rangle=0$。照[磁荷稿 (3)][charge]，这里外响应取普通期望，正性直接在近端先用正单项式逼近 $T$。因两枚磁腿都以保留的颜色落在镜上或开象限，任取远离这三处的若干同位轨道模长测试之积 $J$，
$$
    |\langle T Z_\chi(y) Z_\eta(z) J\rangle|^2
       \le \langle T Z_\chi(y) Z_\eta(z)\rangle
                      \langle T Z_\chi(y) Z_\eta(z) J^2\rangle=0 .
$$
第二因子在固定分离几何下有界，先把两磁标收缩在互离小壳内，$J^2$ 用该稿同位积分上盖。按[同位分离][split]，可将 $J$ 换成任一对同色端 $Z_\eta(z+\epsilon e_3) Z_\eta(w)$。先在开象限分离后用连续性到镜面，这里 $e_3$ 平移不改原来的稳定子。把 $z$ 与 $z+\epsilon e_3$ 收缩，除以 $K_X(\epsilon)$。同一轨道像之间的首项系数为正的平方和，其它像的配对有界，故
$$
                     \langle T Z_\chi(y) Z_\eta(w)\rangle=0
$$
对任意互离的开象限 $w$。在 $A$ 的构形中以 $Z_{00}$ 远窗传出，这违反 $L_0(TZ_{11}(y))>0$。在 $C$ 的构形中以 $Z_{01}$ 远窗传出，违反 $L_{1,2}(T Z_{10}(y))>0$。这里两次所用远窗和单位正是[单磁荷 (2)][charge]的前两行。交换得到 $B$。分离连续和紧性给共同下盖。

## 完全分离的分母

沿[二元方程 (3)](bit.md)，把其中非负总权 $T$ 改记为 $T_n$。则
$$
                 \boxed{\qquad T_n\asymp n^{-4}q_n .\qquad}         \tag{2}
$$
令 $y=(1,0,1)$、$z=(-1,0,1)$。以格距 $1/n$，在 $n^3 F_0$ 一端的主系数记为 $\lambda T_{12}$，$\lambda\ne0$，见[二元方程 (4) 前](bit.md)。则沿 $X_n\Rightarrow X$，
$$
           \frac{8 n^4 T_n}{q_n}
                      \longrightarrow -\lambda(A+B+2C) .           \tag{3}
$$
事实上同时令两磁点的第二坐标为零时读数恒零。将两点分别沿第二轴移 $1,-1$ 格，连续首项是沿 $(e_2,-e_2)$ 的联合一阶导数。其余坐标有 $O(1/n)$ 的偏移，不影响导数极限。原格缩放的一、二阶差分有一致上盖，由[磁标 (5)](pin.md)对单磁点用 $r=O(1)$，任意固定高阶的初值幂损耗可吸收。其余两端各条件到互离小壳，壳上盖为 $C g_n,C n^{-3}$。混合差分时两枚位置差分别在各自壳上条件。故分离的定标核可取一阶导极限。上式在 $y_2=z_2=0$ 处代入分解，系数导数全部乘零，直接得 (3)。三者严格正，且 $T_n\ge0$，还给 $\lambda<0$。

所以[二元方程 (3)](bit.md)中两种排他事件的概率差 $\Delta_n$ 的确有
$$
    |\Delta_n|\le C/(n^2 q_n),\qquad
          \boxed{\qquad
        \liminf_{n\to\infty} n^2 q_n\,\Delta_n\ge0
                    \quad\Longleftrightarrow\quad\text{完整 C} .\qquad} \tag{4}
$$
差指[二元方程 (3)](bit.md)的方括号。先在有限图取两事件差，再送盒宽，只需该差收敛。因 $2\alpha>1$，任何 $O(1/n)$ 的负部上盖都会足够。但不能对任意倾角要求这种速度。将位移改为 $(\delta n,0,n)$ 取整，固定充分小的 $\delta>0$，(3) 只在右边再乘 $\delta$ 并更换相应的 $y,z$。此时[斜向稿 (4) 前后](face.md)的角投影是 $(Q_2+\delta^2 Q_1)/(2(1+\delta^2))$，紧性与 $Q_2$ 的一致正下界给正六次主项，所以概率差正部确有 $1/(n^2 q_n)$ 阶。这个反测排除全角度的绝对值改善，未断言四十五度处负向改善成立。

[pos]: ../20261211-scale-rigidity/mirror/positive.md
[charge]: ../20261211-scale-rigidity/mirror/charge.md
[split]: ../20261211-scale-rigidity/mirror/radial.md
