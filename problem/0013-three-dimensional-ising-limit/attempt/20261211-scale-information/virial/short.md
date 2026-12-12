# 能量方差与两种切口响应的短时差

ising-04，Lacia。固定 [切口响应 (1)–(4)](response.md) 的三维临界磁切线 $X$，一份磁核为 $K$，取 [薄间隙 (2)](slit.md) 成立的 $t>0$，即对任一固定 $X$ 可取几乎处处的 $t$。另用同一尝试的 [位移谱高质量极限 (1)–(8)](../relative/short.md) 及其候选前提。$R_E,R_P$ 是时间核，$\zeta_t$ 是插入两层共同无相互作用间隙所得的能量方差测度。

## 短距极限

置 $a_r=t^2r^3 K(r)^2$，沿 $r\downarrow0$ 取任一列使得 $K(r\,\cdot)/K(r)\to K_*$ 于正半径紧段。写
$$
        U(s)=2\pi\int_s^\infty l K_*(l)^2\,dl,\qquad
        R_{j,*}(s)=\frac12\int m e^{-ms}\,d\chi_{j,*}(m),
$$
其中 $\chi_{j,*}$ 用 [位移谱高质量极限 (2)](../relative/short.md)。则在非负半轴的每一紧段上有局部弱收敛
$$
     \begin{aligned}
          a_r^{-1}\zeta_t(r\,ds)&\longrightarrow U(s)\,ds,\\
          a_r^{-1} r R_j(rs)\,ds&\longrightarrow R_{j,*}(s)\,ds .
     \end{aligned}                                                   \tag{1}
$$
右边在零处均无原子。极限满足
$$
 \boxed{\begin{aligned}
      U(s)&=R_{E,*}(s)+2R_{P,*}(s)-sR_{P,*}'(s),\\
      R_{P,*}''(s)&=4\pi\int_s^\infty
                 \left(l-\frac{s^2}{l}\right)K_*'(l)^2\,dl,\\
     2R_{E,*}(s)+\tfrac83 R_{P,*}(s)-U(s)
       &=2\pi\int_s^\infty l\left[
            K_*^2(l)-\tfrac29 l^2 K_*'(l)^2
                      (1-u)^2 (3+10u+5u^2)
                              \right]dl,\qquad u=s/l .
       \end{aligned}}                                                \tag{2}
$$
因此 [切口差额 (4)](response.md) 的局部缩放极限只用未耦合的短距二点，不需在这一极限中再计算高阶磁矩。

对第一行 (1)，固定 $b>0$，用 $(b-s)_+$ 测试。由 [薄间隙 (2)](slit.md) 换元，得到极限 $\int_0^b(b-s) U(s)ds$。支配收敛在正半径小端用 $4\beta<3$，在无穷大端用 $4\alpha>2$。对任意紧段，稍大一枚三角权给总质量的一致上界。三角权唯一确定非负半轴上的局部有限测度，包括零点质量。第二行用 [高质量稿 (7)](../relative/short.md#正谱的逐档上盖)。确实，积分时间核在 $[0,b]$ 的质量等于对 $(1-e^{-bm})/2$ 取谱积分。低质量端 $4\alpha>2$，高质量端 $4\beta<3$，均可一致去尾。正时间紧段上还可逐次微分，沿 (1) 第二行的收敛为局部光滑收敛。

## 两次径向积分

记 $G=K_*$。按 [同稿 (4)、(8)](../relative/short.md)，在第三轴正时间 $s$，把二维横坐标积掉后有
$$
     (R_{E,*}'',R_{P,*}'')(s)
            =4\int_{\mathbb R^2}(B_{33},-B_{11})(z,s)\,d^2z,\quad
       B_{ij}=\tfrac12(G\partial_{ij}G-\partial_iG\partial_jG).
$$
由大横窗平均和分离核绝对可积得到。乘子上的因子四及正负号也可按 [切口响应 (3)](response.md) 核对。对第一分量将二阶导数改为 $G^2$ 的二阶导数，第二分量作水平分部积分，得到
$$
      R_{E,*}''=U''-8\pi s^2\int_s^\infty G'(l)^2\,dl/l
                 =U''+sR_{P,*}''',
$$
以及 (2) 第二行。两次向无穷处积分给第一行。无穷远的端点项消失，由已引谱上盖及滑动幂。同样积分末行，先在 $s<v<l$ 内交换顺序。$2R_{E,*}+\tfrac83 R_{P,*}-U$ 的二阶导数为
$$
       U''+\tfrac{16\pi}3
          \int_s^\infty G'(l)^2(2l-5s^2/l)\,dl .
$$
用
$$
     \int_s^l (v-s)(2l-5v^2/l)\,dv
             =-\tfrac1{12}l^3(1-u)^2(3+10u+5u^2)
$$
即得 (2)。各步可绝对积分，因 $|G'(l)|\lesssim G(l)/l$，$lG(l)^2$ 在无穷处可积。

## 纯幂短距的符号

若这条列有 $K_*(s)=s^{-d}$，则 $1<d<3/2$。由 [位移谱高质量极限 (3)](../relative/short.md)，
$$
 \frac{(R_{E,*},R_{P,*})}{U}
           =\frac{(d-1,d)}{(d+1)(2d-1)},\qquad
 \frac{2R_{E,*}+\frac83R_{P,*}-U}{U}
           =\frac{(3-2d)(3d-1)}{3(d+1)(2d-1)}>0 .                  \tag{3}
$$
这里 $U(s)=\pi s^{2-2d}/(d-1)$。按 (1)，任意固定 $b>0$ 有
$$
     \lim_{r\downarrow0}\frac{\mathcal D_t((0,br])}{a_r}
       =\frac{(3-2d)(3d-1)}{3(d+1)(2d-1)}
                              \int_0^b U(s)\,ds>0                  \tag{4}
$$
沿该列成立。

若 $X$ 本身已尺度协变，则 (2) 的薄缝渐近对**全部**剂量成立。确实，共同换元给
$$
        A_t(h)=c^2 A_{t c^{d-3}}(ch),\qquad
        E(t)-P(t)=c^3(E(t c^{d-3})-P(t c^{d-3})).
$$
$B_t$ 亦服从同一面积换元，取一个满足渐近的剂量后选 $c$ 即可。此时 $\mathcal D_t((0,\infty))=0$ 由 [仿射稿 (2)](../relative/affine.md) 与尺度律。故短时间的严格正贡献必须由其外部的严格负贡献抵消。用全部 $s$ 上的逐点非负去证所需符号，即使有尺度律也不相容。

**限制。** (2) 中的一般核尚未给定号，(4) 仅用有幂函数极限的列。即使短时定号，也未控制 [切口差额 (4)](response.md) 的总质量。
