# 两枚远外窗的连通对角矩阵元

取[正交点](perpendicular.md)的实际升温场、同一径向窗 $f$，沿 $z$ 用时间序。$A(t,\xi)$ 是中心在 $(t,\xi)$ 的平移磁窗，$\xi=(x,y)$。令
$$
      M_m=\int e^{m z}f(z,\xi)\,dz\,d^2\xi,\qquad
             a_p=\frac{Z M_m^2}{2\omega_p}.
$$
对 $t\ge0$，在两个窗 $A(t,\xi),A(0,0)$ 的两侧各放一个外窗。置
$$
 \begin{split}
    F_p(s_1,s_2;t,\xi)=
       \int e^{ip\cdot(v_1-v_2)}
           \kappa_4\big(
              A(t+s_1,v_1),A(-s_2,v_2), A(t,\xi), A(0,0)\big)
                                      \,d^2v_1\,d^2v_2 .
 \end{split}
$$
$p$ 可取原点的一个固定小复球，$s_i\ge0$。则
$$
     \boxed{\qquad
         H_p(t,\xi)=\lim_{s_1,s_2\to\infty}
                \frac{e^{\omega_p(s_1+s_2+t)}}{a_p}
                                     F_p(s_1,s_2;t,\xi)
                        \qquad}
 \tag{1}
$$
存在，且
$$
      |H_p(t,\xi)|\le C e^{-c(t+|\xi|)},\qquad
      \left|H_p-\frac{e^{\omega_p(s_1+s_2+t)}}{a_p}F_p\right|
            \le C e^{-c(t+|\xi|)}
                                      (e^{-c s_1}+e^{-c s_2}).
 \tag{2}
$$
负 $t$ 时取 $H_p(t,\xi)=H_p(-t,-\xi)$，即两内窗一起平移并交换标号。这次的 $H_p$ 只用于连通对角配对。定义未给累积量改号。

## 每一枚外窗能否获得能隙

记 $D_0=m^2-\Delta$。对任意子集 $J\subset\{1,2\}$，用 $D_0 f$ 替换相应外窗。按[去外腿证明 (2)、(5)](amputation.md)，未作横向积分的四阶累积量模至多
$$
               C e^{-m(s_1+s_2+2t)-\delta\sum_{j\in J}s_j}.
 \tag{3}
$$
此处外窗和内窗可以不同。说明只在部分外窗去壳时的强度。若中间间隔充分大，每侧中心化对的范数至多 $C e^{-\lambda s_i}$，其中 $\lambda=m+\delta$ 用于已去壳腿，$\lambda=m$ 用于未去壳腿。反射计算范数平方，沿原时间轴两个外端同时是该远腿，按[两段投影 (2)](tilted.md)即可。减去的真空二点也有同阶。中间传播在偶非真空空间支付 $2m$。两份交叉配对若有已去壳的外端，该条腿能支付对应时间全长的增益；同一条跨腿含两个外端时其时间差已经含两个 $s_i$。若中间间隔有界，用原四点两外腿投影，分别使用各自真空能量下界，常数吸收有界 $t$。这给 (3)。所有固定阶窗导数同样成立。

另外有纯横向 $C e^{-c(|v_1|+|v_2|+|\xi|)}$ 上盖，用含最大间距的配对和零场四点上界，见[截肢稿 (1)](amputation.md)。取足够小比例作几何平均后吸收复 $p$ 的指数增长和横移积分。以
$\mathfrak D_j=\omega_p^2-\partial_{s_j}^2$
记作用于变换的去壳算子。可使
$$
       \left|\prod_{j\in J}\mathfrak D_j F_p\right|
               \le C e^{-c|\xi|-(2m-\epsilon)t}
                   e^{-(m-\epsilon)(s_1+s_2)
                              -\delta'\sum_{j\in J}s_j}
 \tag{4}
$$
有固定 $\delta'>0$，$\epsilon>0$ 可先足够小，再选 $p$ 域使 $|\omega_p-m|<\epsilon$。不同 $J$ 可取相同常数。横向分部积分在薄管内成立。

## 两侧分别消去余项

对第 $j$ 个间隔变量定义
$$
     (R_j F)(s_j)=
            -\int_{s_j}^\infty
                 \frac{\sinh(\omega_p(v-s_j))}{\omega_p}
                                    (\mathfrak D_j F)(v)\,dv .
$$
其它量暂不写。由 (4)，$R_j F_p$ 绝对收敛，$\mathfrak D_j R_j F_p=\mathfrak D_j F_p$，$R_1 R_2 F_p$ 用双重去壳亦然。两算子在这些表达式上可交换。于是
$$
            (1-R_j)F_p=e^{-\omega_p s_j}d_j
$$
其中 $d_j$ 与 $s_j$ 无关，因原函数有界且 $\operatorname{Re}\omega_p>0$。把两枚恒等算子各写成 $(1-R_j)+R_j$。两侧都取第一项时正好是常数乘 $e^{-\omega_p(s_1+s_2)}$。其余三项，在每个 $R_j$ 处有 $e^{-(m+\delta'/2)s_j}$ 的上盖，其余间隔保留精确的 $e^{-\omega_p s_i}$。系数的 $t,\xi$ 上盖可由在未取余项的间隔上置零，再应用 (4) 得到。乘回 (1) 的因子仍有 $t,\xi$ 的固定指数余量，得 (1)–(2)，包括在小复球中关于 $p$ 的全纯性。不能只把 (4) 的 $m-\epsilon$ 当作 $\operatorname{Re}\omega_p$ 直接取极限。
