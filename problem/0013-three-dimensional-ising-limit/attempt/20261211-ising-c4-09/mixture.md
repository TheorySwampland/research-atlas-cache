# 正实场与正虚场并存时的逐键比较

本端 ising-c4-09。任意有限零场铁磁 Ising 图 $G$，$Z_G(z)=E_{G,0}e^{z\cdot\sigma}$，$M_G(v)=Z_G(\mathrm i v)$。设 $h,v\ge0$。接一枚自由鬼站，向原站的键为 $h$，虚场为零。要求 $(0,v)$ 在加鬼图的首根前。等价地，$v$ 在原图首根前，且
$$
           0\le\phi_G(h,v):=\arg Z_G(h+\mathrm i v)<\pi/2
$$
取自零沿 $s v$ 的连续提升。用 [正虚窗稿 (1)、(2)、(7)](tube.md) 和 [双流删图 (2)](../20261211-conformal-locality/choice/magnetic/delete.md)。

## 删图压差

写 $D\le G$ 表同一站集上逐键减弱，也允许删站并抛掉被删站的场。记
$$
 \begin{aligned}
 A_{G,D}(z)&=\log Z_G(z)-\log Z_D(z),\\
 b_{G,D}(v)&=\log M_D(v)-\log M_G(v),\\
 m_{G,i}(h)&=\partial_i\log Z_G(h),\\
 x_{G,i}+\mathrm i y_{G,i}&=\partial_i\log Z_G(h+\mathrm i v),\qquad
 q_{G,i}(v)=\Im\partial_i\log Z_G(\mathrm i v).
 \end{aligned}
$$
缺站的读数按零。对复场求导均指求复参数的导数。则
$$
 \boxed{\begin{aligned}
      \Re A_{G,D}(h+\mathrm i v)&\ge A_{G,D}(h)-b_{G,D}(v),\\
     q_{G,i}(v)-y_{G,i}&\ge q_{D,i}(v)-y_{D,i}\ge0 .
 \end{aligned}}                                                    \tag{1}
$$
也即归一的比值
$$
             \frac{|Z_G(h+\mathrm i v)|}{Z_G(h)M_G(v)}
$$
随图逐键、逐站、逐虚场坐标非减。这个命题只对本页加鬼首根以前的区间断言。

## 逐站与逐键的闭合证明

整个证明同时考虑在固定 $G,h,v$ 下的全部 $H\le G$ 及 $0\le s\le1$，虚场为 $s v$。在更小图上加鬼仍是删弱，所以均在首根前。[正虚窗稿 (7)](tube.md) 的论证用鬼站的虚磁化等于相位的正切，故任意 $D\le H$ 有
$$
            0\le\phi_D(h,s v)\le\phi_H(h,s v)<\pi/2 .
$$
还知 $x_{D,i}\ge0$，$0\le y_{D,i}\le q_{D,i}(s v)$。从本段起，读数处的虚部默认取 $s v$。写 $Q_H(a,c;z)=E_{H,z}\sigma_a\sigma_c$。由双流删图公式，
$$
  \partial_i Q_H(a,c;z)=
            \sum_{(u,w)=(a,c),(c,a)} G_H(i,u)
               E_K\!\left[e^{-2A_{H,H-K}(z)}
                            \partial_w\log Z_{H-K}(z)\right],       \tag{2}
$$
其中 $G_H(i,u)$ 是零场二点，$K$ 的分布由零场及根站 $i,u$ 决定。若 $G_H(i,u)=0$ 直接取该项为零。由于 $A_{H,D}(h)\ge0$ 可由 GKS 逐键补图与补孤站得到，定义
$$
   d(s)=\max_{D\le H\le G}
     \big[A_{H,D}(h)-b_{H,D}(s v)-\Re A_{H,D}(h+\mathrm i s v)\big]_+ .
$$
这是连续有界非负函数，$d(0)=0$。确实只有有限种站集，键参数取紧盒，所有分母连续非零。

在 (2) 的每一删图 $D=H-K$，记 $\theta=\phi_H-\phi_D\in[0,\pi/2)$。则其被积项的虚部为
$$
   e^{-2\Re A_{H,D}}\big[
                (\cos2\theta)y_{D,w}-(\sin2\theta)x_{D,w}\big]
       \le e^{2d(s)+2 b_{H,D}(s v)}q_{D,w}(s v).
$$
故逐键有
$$
     \Im\partial_i Q_H(a,c;h+\mathrm i s v)
          \le e^{2d(s)} \Im\partial_i Q_H(a,c;\mathrm i s v),
               \qquad \Im\partial_i Q_H(a,c;\mathrm i s v)\ge0 .   \tag{3}
$$
将任一 $D$ 补孤站再逐键加到 $H$。孤站满足 $y_i\le q_i$，而每一键的 $y_i$ 导数正是 (3) 左边。积分得
$$
                 y_{H,i}-y_{D,i}
                     \le e^{2d(s)}(q_{H,i}-q_{D,i}).
$$
于是
$$
 \frac{d}{ds}
  \big[A_{H,D}(h)-b_{H,D}(s v)-\Re A_{H,D}(h+\mathrm i s v)\big]
       \le (e^{2d(s)}-1)\sum_i v_i(q_{H,i}-q_{D,i})\le C d(s),
$$
末步可取固定图、固定窗的常数。对每一对先从零积分后取最大值得 $d(s)\le C\int_0^s d(u)\,du$，故 $d=0$。这同时证明 (1) 的全部断言。未要求 $y_{H,i}\ge y_{D,i}$。

## 复截断二点

记 $\Gamma_{ij}(z)=\partial_i\partial_j\log Z_G(z)$，$C^v_{ij}=\Gamma_{ij}(\mathrm i v)$，$G_{ij}=\Gamma_{ij}(0)$。有
$$
 \boxed{\quad |\Gamma_{ij}(h+\mathrm i v)|
    \le G_{ij} E_K e^{-2 A_{G,G-K}(h)+2 b_{G,G-K}(v)}
    \le \Gamma_{ij}(h)+ C^v_{ij}-G_{ij}\le C^v_{ij} .\quad}        \tag{4}
$$
另有
$$
             \Im\Gamma_{ij}(h+\mathrm i v)\le0,\qquad
             \arg \Gamma_{ij}(h+\mathrm i v)
                         \in[-2\phi_G(h,v),0]                      \tag{5}
$$
在非零时取该段内的辐角。由 (2) 同一来源的首式，
$$
       \Gamma_{ij}(z)=G_{ij} E_K e^{-2A_{G,G-K}(z)}
$$
立即得到 (5) 和 (4) 首个上盖。第二个上盖用 $a=e^{-2A(h)}\in[0,1]$、$b=e^{2 b(v)}\ge1$ 时 $ab\le a+b-1$。还可保留逐项乘积用 Hölder。

尤其 $\phi_G$ 的任意两个实场正坐标混合二阶导数非正。对 $h'\le h$ 非负，沿 $h'+s(h-h')$ 积分时，各虚磁化 $y_i$ 非增。由 (4) 沿 $s h$ 积分还得
$$
    m_{G,i}(h)\ \le\ x_{G,i}(h,v)\
       \le m_{G,i}(h)+\sum_j (C^v_{ij}-G_{ij})h_j .                  \tag{6}
$$
下界用 [任意虚部的磁化实部 (1)](coefficient/minimum.md)，另见[模比较 (2)](deform/modulus.md)。沿 $s v$ 积分给出
$$
   0\le \phi_G(h,v)-m_G(h)\cdot v
                       \le h\cdot(q_G(v)-Gv).
                                                                    \tag{7}
$$

(4) 末两式和 (5)–(7) 可在任何非负探测窗上使用，(5) 的扇形为凸锥。按自由耗尽及格胞极限传至实际磁切线时，只需固定非负光滑紧支的实、虚窗，要求加鬼首根倒数小于一，以便充分晚的近似图仍在上述区域。所用输入为[固定窗矩收敛与指数矩](../20261211-critical-magnetic-path/paper/field.tex)。原格有限支撑同样可用。此处尚未取得任意有号实场下的 (4)。

## 两种放宽

以下由本端 audit_radius 给出。第一，在 (4) 中仍要求 $v$ 在原图首根前，$h,v\ge0$。只需对每个可能根分量 $K$，把其上两种场都置零后，在保留原图所有键的图上处于加鬼首根前。特别可先去掉 $i,j$ 两端的场以及所有必经割点上的场检验此条件。确实令
$$
     R_G(h,v)=\log |Z_G(h+\mathrm i v)|-\log Z_G(h)-\log M_G(v).
$$
原图首根前 $R_G$ 对实场和虚场两个方向都逐坐标非减，使用[实部下盖](deform/modulus.md)和[虚部上盖](tube.md)。先把 $K$ 上的场清零，$R_G$ 只减，$R_{G-K}$ 不变。剩余场可用 (1)，故原场也有 $R_G\ge R_{G-K}$，正是 (4) 用到的第一行。

第二，若同分量的 $i,j$ 间只有一条简单正键路径 $P$，则任意有号实场 $h$、$|w|\le v$ 且 $v$ 在原图首根前时仍有 $|\Gamma_{ij}(h+\mathrm i w)|\le C^v_{ij}$。这里允许 $i=j$。路径外每个分量至多连接路径的一站。把该站留作边界，按其正负自旋对整个分量求和。其两份条件配分的对数差的一半加给该站为有效场，路径两端的协方差由这条链读出。[有号相位比较 (2)](signed.md) 用分量连接该站的实键作实增量，给有效虚部的绝对值上盖为在纯正虚窗时的有效虚角。参考角的条件可由[正虚窗删站论证](tube.md)逐分量得到。纯虚时有效角非负，沿 $sv$ 非减，记终点链角为 $\eta$。整条路径上对应的配分沿此曲线不为零，由正锥首根连续性得 $\eta$ 在链的首根前。链的端点截断二点恰为
$$
                \frac{\prod_{e\in P}\tanh J_e}{Z_P(z)^2},
$$
$Z_P$ 为零场归一配分，$z$ 为有效场。可用转移矩阵行列式，也可由双流删图时根必覆盖整条链得到。由[有号模比较](signed.md)，$|Z_P(z)|\ge Z_P(\Re z)M_P(\eta)\ge M_P(\eta)$，即得所述上盖。
