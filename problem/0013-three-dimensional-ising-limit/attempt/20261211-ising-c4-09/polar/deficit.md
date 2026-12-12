# 全强度磁荷损失的小剂量比最优常数

本页采用[首根与三次能量 (1)](../limit.md)、t13s [去一腿六点 (1)][six]、[正实部谱 (2)][pick]及[谱矩截断 (2)–(3)](../deform/cutoff.md)。这些是同一固定模型上的候选输入。在此证明，只要把其中一侧的剂量乘充分小的常数，就能把三次项的最佳比逐窗原样传到任意强度的磁荷损失。这不是两场等强度的比较。

## 结论

对任意两条实际切线的正倍数 $U,V$，假定径向二点核的双向比值有界。令 $h$ 取非负非零有界紧支体窗，写
$$
 \begin{aligned}
       L_Z(h)&=|h|-Q_Z(h),\qquad |h|=\int h,\\
       A_Z(h)&=-[s^3]Q_Z(sh),\qquad B_Z(h)=[s^5]Q_Z(sh),\\
       c&=\inf_h A_V(h)/A_U(h),\qquad
       \Theta(t)=\inf_h\frac{L_V(th)}{t L_U(h)} .
 \end{aligned}
$$
这些下确界也可只对光滑窗取。$0<c<\infty$ 由三次能量比较。由正谱及 $A_U(h)>0$ 知分母非零。存在 $t_0>0$ 使
$$
                  \boxed{\qquad \Theta(t)=t^2 c
                            \qquad(0<t\le t_0) .\qquad}             \tag{1}
$$
还可保留一项严格余量。令 $b_Z(h)=DQ_Z(h)$，$R_{2,Z}$ 取[截断稿](../deform/cutoff.md)记号，
$$
    R_{2,Z}(h)=\frac{3L_Z(h)-D L_Z(h)[h]}2.
$$
有固定 $C$，缩小 $t_0$ 后
$$
       \boxed{\quad
           \frac{L_V(th)}t\ge t^2 c
                  \left[L_U(h)+(1-Ct^2)R_{2,U}(h)\right].
           \quad}                                                  \tag{2}
$$
$C,t_0$ 只需依赖模型及二点双向比值上盖。任意非零有限窗的 $R_{2,U}$ 严格正。

## 余项与一阶控制

用总质量 $|h|$、支撑在 $[0,F_Z(h)^2]$ 的[正谱][pick]，$F$ 表首根倒数，置 $\eta(\lambda)=\lambda/(1+\lambda)$。有
$$
 \begin{aligned}
        L_Z(h)&=\int\eta\,d\rho,\quad
        A_Z(h)=\int\lambda\,d\rho,\quad
        B_Z(h)=\int\lambda^2\,d\rho,\quad
        R_{2,Z}(h)=\int\eta^2\,d\rho,\\
        A_Z(h)-L_Z(h)&=\int\frac{\lambda^2}{1+\lambda}\,d\rho
                               \ge R_{2,Z}(h).
 \end{aligned}                                                       \tag{3}
$$
因此 $R_{2,Z}(h)\ge B_Z(h)/(1+F_Z(h)^2)^2$。另外[截断稿 (2)–(3)](../deform/cutoff.md)给
$$
            0\le D L_Z(h)[w],\ D R_{2,Z}(h)[w]\le |w|
                                        \qquad(w\ge0),              \tag{4}
$$
这里两项均在 $[0,|w|]$ 内。具体地将 $b_Z(\sqrt s h)[w]$ 写成正测度的 Laplace 变换，两个导数的积分核是 $1-e^{-v}$ 和 $1-(1+v)e^{-v}$。固定有界紧支可测窗可用一致有界的格胞或光滑逼近。弱星收敛时二点近对角可积、分离核连续给磁窗二次收敛，Wick 和局部磁荷一次界传递指数及固定方向的导数，故 (3) 中所用泛函除首根外也都连续。首根用[首根稿](../limit.md)的 Hurwitz 传递。

## 在坏窗内部取最大值

固定 $h$，令 $v$ 在 $0\le v\le h$ 中最大化
$$
            J(v)=t^2c[L_U(v)+\theta R_{2,U}(v)]-L_V(tv)/t,
                         \qquad 0\le\theta\le1.
$$
极大点存在，由有界密度的弱星紧性和以上连续性。若最大值为正，则 $v\ne0$，对任意 $0\le w\le v$ 可沿 $v-s w$ 向下移动。由 (4)
$$
           |w|-b_V(tv)[w]\le 2c t^2 |w| .
$$
GHS 与沿线积分给 $L_V(tw)\le 2ct^2 |tw|$，同时适用于**每一个**子窗。由 (3) 和首根单调性
$$
      A_V(tw)\le(1+F_V(tv)^2)L_V(tw)
                      \le 2ct^2(1+F_V(tv)^2)|tw| .
$$
以[首根与三次能量 (1)](../limit.md)对全部非零子窗取上确界，得到
$$
      F_V(tv)^2\le 2C_0ct^2(1+F_V(tv)^2).
$$
故充分小 $t$ 下，$F_V(tv)^2\le 4C_0ct^2$，$F_V(v)^2\le 4C_0 c$。再由[双向二点比较 (2)](../limit.md)有 $F_U(v)^2\le C_1$。$C_1$ 不依赖 $t,h,v,\theta$。

## 五次余项的严格吸收

由[六点稿 (1)][six]，$B_V(v)\le C_2 B_U(v)$，因为五次能量只是两枚三标直径核共用一端。按 (3) 在上述极大点有 $B_V(v)\le C_3 R_{2,U}(v)$，$C_3=C_2(1+C_1)^2$。保留 $V$ 的五次下盖及 $U$ 的确定余项，
$$
 \begin{aligned}
      L_V(tv)/t
        &\ge t^2 A_V(v)-t^4 B_V(v)\\
        &\ge t^2 c\left[L_U(v)+(1-C_3t^2/c)R_{2,U}(v)\right].
 \end{aligned}
$$
令 $\theta=1-C_3t^2/c$，取 $t_0$ 使 $\theta\ge1/2$，与正最大值矛盾。于是 (2) 对任意 $h$ 成立。对固定 $h$ 以 $s h$ 替代并送 $s\downarrow0$，再在窗上取下确界给 (1) 的反向。

## 对微观替换的意义

回到[局部接触稿 (2)](contact.md)中的 $X,Y$，其共同短距极限为 $U,V$。在每枚入选胞放任一非零固定非负微观窗 $p$，以 $p$ 的总质量归一。将待替换子源乘小比例 $r\in[0,1]$，仅对此部分作替换，其余保留。两场替换后，原选择子源上的有效倍数分别为
$$
             1-r\frac{L_U(p)}{|p|},\qquad
             1-r\frac{L_V(tp)}{t|p|}.
$$
这由[保质量替换](variation.md#保留总质量的小胞代换)取 $s=|p|$，模板 $p/|p|$。固定 $s,t$ 不要求小，只要单胞的正磁荷非零，界面间隔可随后依它选取。现在令 $r\downarrow0$，用[逐位置一致导数](contact.md#非负子源方向的一致导数)，即得
$$
   \lim_n \left\|\left( H_n/t-
            \frac{L_V(tp)}{t L_U(p)} L_n\right)_+\right\|_{L^1(\mu_n)}=0.
$$
因此局部接触稿第二项中的系数还可取 $\Theta(t)$，对任意 $t>0$ 皆如此。先固定一枚模板再取极限，最后用 $L_n$ 一致有界和总质量上盖取下确界。可 (1) 表明在小剂量比内，此类一次方向的全强度代换不比全部极弱模板给出更小的系数。由 (2) 若要逼近这个最佳比，还必须有 $R_{2,U}(p)/L_U(p)\to0$。

[six]: ../../20261211-tangent-uniqueness/field/wedge/six.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
