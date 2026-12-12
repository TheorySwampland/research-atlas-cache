# 全排名接触下放到切出的块

Lacia，`ising-c4-01`。候选。使用[切壁估计 (3)–(4)](wall.md)、[任意起点计数 (6)](../rank/cone.md)及[形状严格性 (2)](shape.md)。设 $(A,B)$ 为[形状稿](shape.md)中的任一共同短距极限对。只用正窗，故全排名有序。第一节实际上只需两场全排名有序且单位一致可比。$k_Z$ 包括终点，各份非负有界紧支。

## 一枚阈值的局部排名

设 $f=\sum_i f_i$，对两场实压差可用同一费用 $W$，即[切壁稿 (1)](wall.md)。写 $\lambda_{j,Z}=\lambda_{j,Z}(f)$，固定
$$
      \lambda_{n,A}=1,\qquad \lambda_{n,B}<1/(1-r),
                          \qquad 0<r<1/16 .
$$
记 $C_Z(t)=\sum_i k_Z(t f_i)$。令 $N_r$ 为全部对子 $(i,j)$ 中满足下列条件的个数，
$$
        1-4r\le \lambda_{j,A}(f_i)\le1+4r,\qquad
          \frac{\lambda_{j,A}(f_i)}{\lambda_{j,B}(f_i)}>1-8r.
$$
有统一的 $c,C>0$ 使
$$
 \boxed{\quad
        N_r\ge 1+C_A(2c r)- C r^{-2} W\log(e+n/W)
           \ \ge\ 1+k_A(c r f)-C' r^{-2}W\log(e+n/W).
 \quad}                                                            \tag{1}
$$
因此如果 $W=o(n)$ 且对每个充分小的固定 $s>0$ 都有 $\liminf k_A(s f)/n>0$，则任意趋于接触的整窗列，在每个固定的 $r$ 上都迫使正比例的子排名也接近。若 $W\log(e+n/W)=o(1)$，则不需要后一个计数条件，至少有一个子排名。单窗情形不提供真正的缩减。

**证明。** 用 $E=C r^{-2}W\log(e+n/W)$，允许 $C$ 改变。由[有限能量单根](../terminal/measure.md)和假设，$k_A(f)=n$，$k_B((1-r)f)\le n-1$。按切壁稿 (4) 得
$$
     n\le C_A(v)+E,\qquad
     C_B(u)\le n-1+E,\qquad
                v=1/(1-r),\quad u=(1-r)/(1+r).
$$
令 $w=1/(1-4r)$。任一计入 $C_A(w)$ 而未计入 $C_B(u)$ 的 $(i,j)$ 都计入 $N_r$。事实上 $\lambda_{j,B}(f_i)<(1+r)/(1-r)<1+4r$，且 $\lambda_{j,A}(f_i)\le\lambda_{j,B}(f_i)$，再用 $(1-4r)(1-r)/(1+r)>1-8r$。因此
$$
       N_r\ge C_A(w)-C_B(u)
                  \ge1+C_A(w)-C_A(v)-2E .
$$
$w-v\ge3r$。按任意起点计数，对每份 $C_A(w)-C_A(v)$ 中的增量给出 $k_A(2c r f_i)$ 的下盖。可在 $(v,w)$ 内略缩区间，两头避根并保留 $2r$ 长度，再减小固定 $c$ 即允许右端碰根。对 $c r f$ 再用切壁稿 (4)，取移动量 $1/2$，费用为 $O(c r W\log(e+n/(c r W)))=O(E)$。得 (1)。

## 任意多块与相对尺度

取满足[形状稿两项条件](shape.md)的族 $\mathcal F$，并要求其成员都支在单位立方内。给任意有限多个内部两两不交的立方 $Q_i=x_i+L_i[0,1]^3$，允许直接接面。各份形如
$$
     f_i(x)=a_i p_i((x-x_i)/L_i),\qquad p_i\in\mathcal F,quad a_i>0.
$$
各立方的位置、大小、幅度和总数均可随列变化。对场对 $(A,B)$ 写
$$
      A_i=A(L_i\,\cdot)/g_A(L_i),\quad
      z_i=a_i L_i^3 g_A(L_i),\qquad
      H=\sum_i\Pi_{A_i}(z_i),\qquad S=\sum_i z_i .
$$
当 $S/H$ 充分小，在 $\lambda_{n,A}=1$ 的一切这样的表上，存在统一 $\delta>0$ 使
$$
             \boxed{\qquad \lambda_{n,A}/\lambda_{n,B}
                                          \le1-\delta .\qquad}     \tag{2}
$$
特别允许 $\min_i z_i\to\infty$。这是各块分别位于高排名范围时的排除。不要求将整张窗平移伸缩后具有任何 $L^1$ 紧性，也不需要各块的自方差有上盖或交叉协方差比 $n$ 小。

**块上计数。** 对任意固定 $s>0$ 有
$$
         k_A(s f_i)\le C_s\Pi_{A_i}(z_i),\qquad
         k_A(s f_i)\ge c_s\Pi_{A_i}(z_i)\quad(z_i\ge C_s).         \tag{3}
$$
上界由原点 Lee–Yang 乘积，根倒数至少一的项对 $K_{A_i}(s z_i;p_i)$ 至少贡献 $\log2$。该实压强由 $C_s\Pi_{A_i}(z_i)$ 上盖，用[形状稿 (4)](shape.md)证明中齐次磁化乘场强的比较及体压固定倍率比较。

下界可用[体压稿 (8)](../../20261211-tangent-uniqueness/field/pressure.md)及[原格计数 (3)](../../20261211-tangent-uniqueness/field/zero.md)的同宽证明。具体地，对固定 $0<e<1$，当 $z_i$ 足够大，有
$$
       K_{A_i}(e s z_i;p_i)\ge c_s\Pi_{A_i}(e z_i)
                         \ge c'_s e^\rho\Pi_{A_i}(z_i),
                  \qquad \rho=3/(3-\beta)<2 ,
$$
$c_s,c'_s$ 可独立于 $e$。第一项由压强主项，在正质量窗族里有一致的正水平超集体积下盖，因为 $L^1$ 紧、闭包不含零且有共同上盖及支撑。主项比较对这族统一，由有限个固定光滑窗作 $L^1$ 网，再以齐次磁化乘场强上盖控制误差为 $C_s\Pi_{A_i}(e z_i)$ 乘网宽。第二项是[体积热谱稿 (3)](../walk/bulk.md)的倍率估计。令 $T(t)=t K'_{A_i}(t;p_i)/2$，$K/2\le T\le K$，并有 $k_A(s f_i)\ge T(e s z_i)-2 e^2 T(s z_i)$，直接按 $t^2\lambda^2/(1+t^2\lambda^2)$ 分项。先取 $e$ 小再取 $z_i$ 大，即得 (3)。

**合并。** (2) 中的 $W$ 可取 $C S$，因为在 $Q_i$ 内按到壁距离积分 $g_A$，近壁奇性按 $\beta<1$ 可积。对 $B$ 同样成立，使用全尺度可比。固定 $s>0$ 后，$z_i<C_s$ 部分的 $\Pi_{A_i}(z_i)$ 总和为 $O_s(S)$，由凸性和体压紧区间上盖。故
$$
                       c_s H-O_s(S)\le C_A(s)\le C_s H .           \tag{4}
$$
再由切壁稿 (4) 得 $n\le C H+C S\log(e+n/S)$，所以当 $S\le H$ 时 $n\le C' H$，用 $x\le C+C\log(e+x)$ 蕴涵 $x$ 有界。若 $S/H\to0$，则 $W\log(e+n/W)=o(H)$。

现在按[形状稿 (2)](shape.md)选足够小的固定 $r$，使对子排名的近接触条件不可能成立，所以 $N_r=0$。若整窗比仍趋一，则由 (1)、(4) 得 $N_r\ge c_r H-o(H)>0$，矛盾。由 $\Pi_{A_i}(z_i)\gtrsim z_i^{3/(3-\alpha)}$ 于 $z_i\ge1$，可见 $\min_i z_i\to\infty$ 确实足够。各块振荡在根附近时，单用 $S/H$ 并不保证 (2)，此处使用了各 $p_i$ 所属的固定形状族。

## 给定误差时截成一枚方差可控的窗

还有一个不预设各块形状的有限精度版本。设一列场对及窗在 $g_A(1)=1$ 的共同空间单位下满足
$$
  \lambda_{n,A}(f)=1,\qquad \lambda_{n,B}(f)\to1,\qquad
  \|f\|_\infty\le C_*,\quad \int f\le C_* n,\qquad
  \liminf \frac{k_A(s f)}n\ge b_s>0\quad(0<s<s_*).
                                                                    \tag{5}
$$
最后的条件只对每个固定 $s$ 使用。给定任意充分小的固定 $r>0$，选有限的 $L\ge1$ 使
$$
                    C_*' L^{-\alpha}(1+\log L)
                                      \le r^2 b_{cr}/4 ,
$$
$c$ 取 (1) 中的常数，$C_*'$ 允许依赖 $C_*$。则在列中充分晚时，有一枚边长 $L$ 的立方 $Q$，和一项排名 $j$，使 $u=f\mathbf1_Q$ 满足
$$
       \frac{\lambda_{j,A}(u)}{\lambda_{j,B}(u)}>1-8r,
       \qquad
       \frac{V_A(u)}{\lambda_{j,A}(u)^2}\le C_*'' L^{6-2\alpha},
                 \qquad j\le C_*''L^3 .                            \tag{6}
$$
事实上按边长 $L$ 的格切开，选平移使 $W\le C_*' n L^{-\alpha}$，用[切壁稿末节](wall.md)。由 (1) 的末项得到一枚 $N_r$ 中的对子。方差用立方内的二点行和直接上盖，近处指数 $2\beta<3$，大距离用 $2\alpha$。排名用 $k_A(2u)\log2\le K_A(2;u)\le C_*''L^3$。这就得到 (6)。有需要时可以共同磨光，稍放宽 $r$ 和常数即可。

若 $b_s\gtrsim s^p$，则可取任意固定 $\xi>0$ 后 $L=C_\xi r^{-(2+p+\xi)/\alpha}$。因此给定精度后只需多项式量级的方差和排名。但方差上盖仍随精度恶化，不能直接以[有限方差的严格间隙](../terminal/profile.md)排除 (5)。最后一项假设也未由所有正源的全排名界推出，许多首根强度接近且远隔的副本就可缺少较小剂量的计数。
