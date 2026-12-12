# 有号窗的交叉项代价

Lacia，`ising-c4-01`。有限铁磁图候选，使用[鬼点稿](ghost.md)及其引用。$J\ge0$，实向量 $h,w$ 都允许混号。选 $a,b,v\ge0$ 使 $h=a-b$，$H=a+b$，$|w|\le v$。$v$ 在原图首根前。令 $C=\Gamma^G(i v)$，$C(f,g)=\sum C_{ij}f_i g_j$。正图在非负向量上 $C(f,g)\ge0$。下文写
$$
     R_G(h,w)=|Z_G(h+i w)|/Z_G(i w),
$$
由[无零管](../angle/tube.md)及翻号对称，分母严格正。

## 加权比较

对所有删弱图 $D\subset G$，$R_D(h,w)^2$ 关于 $h,w$ 联合展开的系数都非负，参见[鬼点稿 (4)](ghost.md)。还用 $M_D(z)=Z_D(z)/Z_D(0)$，则 $[M_D(i w)/M_G(i w)]^2$ 的系数也非负，用 [t13t 删图 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)。两者在 $|w|\le v$ 均绝对收敛，先以非负变量估计即可。对复场协方差删根，逐根取模后得
$$
 \begin{aligned}
   |\Gamma_{ij}^G(h+i w)| R_G(h,w)^2
    &\le \sum_L w^G_{ij}(L)
           [M_D(i w)/M_G(i w)]^2 R_D(h,w)^2\\
    &\le \sum_L w^G_{ij}(L)
           [M_D(i v)/M_G(i v)]^2 R_D(H,v)^2,\qquad D=G\setminus L.
 \end{aligned}                                                      \tag{1}
$$
若
$$
                           \phi_G(H,v)\le\pi/2,                      \tag{2}
$$
由[鬼点稿 (2)](ghost.md)，可将 (1) 右侧上盖为 $C_{ij} R_G(H,v)^2$。

## 抵消的代价

仍假定 (2)。写
$$
             A=C(a,b),\qquad B=\min_{\eta=\pm1} C(H,v-\eta w).
$$
若 $2A+B<1$，则
$$
 \boxed{\quad
       R_G(h,w)\ge(1-2A-B) R_G(H,v),\qquad
       |\Gamma^G_{ij}(h+i w)|\le\frac{C_{ij}}{(1-2A-B)^2}.\quad}   \tag{3}
$$
这里 $a,b$ 可取正负部，$v=|w|$。损失只读实场正负部之间的配对和实场对反号虚部的配对，不直接含实场的同号自配对，也没有 $M_G(i v)^{-2}$。

先设 $w=v$，对 $0\le x,y\le1$ 考察
$$
    T(x,y)=\log R_G(xa+yb,v)-\log R_G(xa-yb,v).
$$
两轴为零。混合偏导分别是正、负实场下的 $\Re\Gamma(a,b)$ 相加。将 (1)、(2) 用于 $xa\pm yb$，由相位单调性可知所需范围仍在，得
$$
                     T_{xy}\le A(1+e^{2T}).
$$
上解 $U=-\log(1-2Axy)$ 满足 $U_{xy}=2A e^{2U}\ge A(1+e^{2U})$，故 $T\le U$。这里比较只用积分。若 $T-U$ 在坐标轴非正，混合偏导上盖为 $L(T-U)_+$，则 $(T-U)_+$ 由自身二重积分的 $L$ 倍上盖，迭代 $n$ 次在单位方形上界为原上确界乘 $L^n/(n!)^2$。所用指数函数在两函数的紧值域上 Lipschitz。

再取达到 $B$ 的符号，写 $d=v-\eta w$，考察
$$
       S(t,s)=\log R_G(tH,v)-\log R_G(t h,v-s d)
                           \qquad(0\le t,s\le1).
$$
$S(0,s)=0$，$S(t,0)\le-\log(1-2A t^2)$。因 $|v-s d|\le v$，(1) 给
$$
             S_{ts}\le B e^{2S}.
$$
此处混合偏导至多 $|\Gamma_{t h+i(v-s d)}(h,d)|$，按 $|h|\le H$ 求和。上解
$$
       V(t,s)=-\log(1-2A t^2-Bts),\qquad
       V_{ts}=B(1+2A t^2)e^{2V}
$$
在边界亦合要求。故 $S\le V$。取 $t=s=1$ 并用 $R_G(h,-w)=R_G(h,w)$ 得 (3)。

## 不用鬼点的另一种范围

只假设 $v$ 在原图首根前，记 $E=C(H,H)$。若 $E<2\log 2$，则
$$
 \boxed{\quad R_G(h,w)\ge 2-e^{E/2},\qquad
         |\Gamma_{ij}(h+i w)|\le
                     C_{ij}\frac{e^E}{(2-e^{E/2})^2}.\quad}       \tag{4}
$$
若 $w=v$ 或 $w=-v$，还可在**所有** $E$ 下用
$$
        |\Gamma_{ij}(h+i w)|\le C_{ij} e^E/M_G(h)^2.              \tag{5}
$$

先证每个弱图 $D$ 都有 $R_D(tH,v)^2\le e^{Et^2}$。作为复 $t$ 的整函数，$Z_D(tH+i v)Z_D(-tH+i v)/Z_D(i v)^2$ 偶，指数型，所有零点在虚轴。实部严格正或负时用多变量 Lee–Yang，$H$ 的零坐标可由正向逼近，极限在零处为一。按 Hadamard 分解配对共轭根，因函数偶且阶至多一，所得乘积为 $\prod_j(1+t^2/r_j^2)$，其中 $\sum r_j^{-2}=C_D(H,H)\le E$。故所求上盖成立。

记 $f(t)=\log R_G(t h,w)$。$f(0)=f'(0)=0$，由 (1) 得
$$
                  f''(t)\ge -E e^{Et^2-2f(t)}.
$$
由 (1) 对每个探测对给绝对值上盖，故同一估计亦给 $f''(t)\le E e^{Et^2-2f(t)}$，以及无额外假设的
$$
              |\Gamma_{ij}(h+i w)|R_G(h,w)^2\le C_{ij} e^E.       \tag{6}
$$
当 $0\le E<2\log 2$，取 $u=Et^2$，$g(t)=\log(2-e^{u/2})$，有
$$
           g''e^{2g}= E(e^u-2(1+u)e^{u/2})\le -E e^u .
$$
最后一步因为 $e^{u/2}\le1+u$，在该区间可直接比较一阶导数。$g(0)=g'(0)=0$。右侧 $-E e^{u-2f}$ 是 $f$ 的非减函数，故与上文同样的二重积分比较给 $g\le f$。从 (6) 得 (4)。若 $w=\pm v$，则[相位推论](../angle/consequence.md)直接给 $R_G(h,w)\ge M_G(h)$，所以 (6) 也给 (5)。

## 切线

同一方差单位的磁场切线与实光滑紧支窗下，$h=a-b$、$|w|\le v$ 与非负约束由格胞积分保持。自由耗尽及磁极限沿[鬼点稿](ghost.md)末节的次序，(1) 的推论、(3)–(6) 在相同的严格域内对任意两枚非负光滑紧支探测窗成立。$|h|$ 可用光滑上盖。若只触及 (2) 的等号，原图仍在首根前，可先缩小 $v,w$。实际分母的非零性由[相位推论](../angle/consequence.md)传递。上述损失尚不能排除有号稀疏阵列上的复零点分离。

## 任意强度的另一项上盖

在 (6) 中还可按正负虚窗分解控制分母。设 $w=c-d$，$v=c+d$，$c,d\ge0$，仍只要求 $v$ 在首根前。则
$$
  |\Gamma_{ij}(h+i w)|\le
         C_{ij}\exp\{E+4 C(c,d)\}/M_G(h)^2 .                       \tag{7}
$$
事实上 $M_G(i w)\le e^{2 C(c,d)} M_G(i v)$，把 $\log M_G(i(xc+yd))$ 的混合导数在 $[0,1]\times[-1,1]$ 积分即可。混合导数的模至多 $C(c,d)$，用纯虚场协方差的非负级数。配合[有号管](../angle/consequence.md)得 $R_G(h,w)\ge M_G(h)e^{-2C(c,d)}$，代入 (6)。若 $h\ge0$，还有 $R_G(h,w)\ge1$ 无须指数代价，由[鬼点稿 (4)](ghost.md)在固定 $w$ 时 $M_D(i w)^2\ge0$ 直接可见。使用 [c4-09 的实场模比较](../../20261211-ising-c4-09/coefficient/minimum.md) 可在 $h\ge0$ 时进一步给 $R_G(h,w)\ge M_G(h)$，且 (5) 可用任意 $w$ 满足 $|w|\le v$。

## 保留实磁场损失

由 [09 端加鬼比较 (1)、(4)](../../20261211-ising-c4-09/mixture.md)，在 (2) 下有
$$
       \frac{R_D(H,v)}{M_D(H)}\le
       \frac{R_G(H,v)}{M_G(H)} .
$$
代入 (1) 的最后一行，按同稿 (4) 即得
$$
       |\Gamma_{ij}^G(h+i w)| R_G(h,w)^2
            \le [\Gamma_{ij}^G(H)+C_{ij}-G_{ij}] R_G(H,v)^2.
$$
所以 (3) 的第二项还可加强为
$$
     |\Gamma_{ij}^G(h+i w)|
               \le\frac{\Gamma_{ij}^G(H)+C_{ij}-G_{ij}}
                             {(1-2A-B)^2}.                         \tag{8}
$$
条件 (2) 的端点由连续性。以实际切线上的非负探测窗求和时，分母与探测站无关，故同一加强成立。
