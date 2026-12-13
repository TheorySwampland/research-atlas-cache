# 每个非零偶角动量都在首个允许幂出现

取[三角形及交叉色散 (1)–(3)](martin.md)、[逆振幅 (1)](range.md)及[低端完备性 (1)](complete.md)的范围，仍为严格升温、零场的同一实际欧氏分支。记 $S=4m^2$，$h=s-S$。在 $s$ 壳取
$$
      t=-h(1-\cos\varphi)/2,\qquad u=-h(1+\cos\varphi)/2 .
$$
$\mathcal M_n$ 是振幅 $A$ 的第 $n$ 个角 Fourier 系数，上缘为[全空间物理分波 (1)](angular.md)。对每一枚正偶数 $n$，
$$
 \boxed{\quad
    \lim_{h\to0}\frac{\mathcal M_n(S+h)}{h^n}
       =L_n=\frac{2}{\pi\,4^n}
              \int_S^\infty D(v,S)\frac{dv}{v^{n+1}}>0 ,
            \qquad
    L_n\sim \frac{64\pi m}{(4S)^n n\log^2 n} .
        \quad}
 \tag{1}
$$
第一式包括阈下及物理上缘，第二式沿正偶数趋于无穷。$D$ 是[吸收分波和 (1)](martin.md)，在端点用单调极限。这消除了[角障碍 (7)](repulsive.md)中固定的非零偶角通道可能恒零、或起始次数更高的两个可能。逆振幅的 $R_n$ 在零点恰有 $n$ 阶极点。$n<0$ 时用 $|n|$。

## 从阈下作交叉积分

先令 $-S<h<0$。$t,u$ 落在实三角形的边及内部。固定 $s$，以 $t,u$ 为能量变量用[两次减法 (3)](martin.md)。对 $n\ge 2$ 取谐波，常项及中央减法均消失。置
$$
     q(v,h)=\frac{h}{(\sqrt{v+h}+\sqrt v)^2} .
$$
有
$$
       \mathcal M_n(S+h)
             =\frac2\pi\int_S^\infty
                        \frac{D(v,S+h)}{\sqrt{v(v+h)}} q(v,h)^n\,dv .
 \tag{2}
$$
事实上 $1/(v-t)$ 的第 $n$ 系数为 $q^{|n|}/\sqrt{v(v+h)}$，由 Poisson 核求和或直接取留数。$1/(v-u)$ 再乘 $(-1)^n$。应先截断 $v$ 求谐波，再用含减法的 $O(v^{-3})$ 界撤截断。(2) 按实角全程确定正号，且与[阈值延拓 (4)](corner.md)相同。后一识别由小转移域在实三角形中相同，在 $h$ 近零时全角都在此域。

由[角障碍](repulsive.md)及[逆振幅](range.md)，每枚 $n$ 的左端除以 $h^n$ 有有限极限，允许先为零，在整份对数支及上下边缘都相同。右端为非负，$D(v,S+h)$ 随 $h\uparrow0$ 非减。对 $n=2$ 用 Fatou 得
$$
                         \int_S^\infty v^{-3} D(v,S)\,dv<\infty .
 \tag{3}
$$
特别是[正矩延拓](martin.md)的可积性本身到达闭端。在 $-S/2<h<0$ 用 $D(v,S)$ 给每个固定 $n$ 作支配，(2) 便得 (1) 的等式。$I_0$ 在阈值右侧小段严格正，故全部 $L_n>0$。相应地
$$
          (4S)^n L_n=\frac{2S^2}{\pi}
               \int_S^\infty (S/v)^{n-2}\,v^{-3}D(v,S)\,dv
 \tag{4}
$$
沿 $n=2,4,\ldots$ 是 $[0,1]$ 上的严格正矩列，变量为 $(S/v)^2$，其每个有限 Hankel 矩阵正定。由多项式一致逼近，该序列决定整份带权吸收密度 $v^{-3} D(v,S)$ 至零测集。

## 吸收部分可以先越过交叉阈值

任取有限 $B>S$。设 $y=v-S>0$ 足够小，则 $D(v,z)$ 在 $|z|\le B$ 全纯且有
$$
 \begin{aligned}
    D(v,z)&=I_0(v)+O_B\!\left(y^2(1+|\log(y/S)|)^C\right),\\
    I_0(v)&=\frac{16\pi^2\sqrt v}
               {(\log(m/(\sqrt v-2m))+2\pi R_0(2m-\sqrt v))^2+\pi^2}
             \ \sim\ \frac{32\pi^2 m}{\log^2(y/S)}.
 \end{aligned}
 \tag{5}
$$
由[实际低端酉性](complete.md)得 $I_n=|\mathcal M_n(v+i0)|^2/(16\sqrt v)$。对 $|n|\ge2$，[共同幂界 (3)](corner.md)给 $C^{|n|+1} y^{2|n|}(1+|\log(y/S)|)^C$，乘上 Chebyshev 至多损失 $(C_B/y)^{|n|}$，求和即得。零通道直接用[确切分母 (1)](repulsive.md)。在 $|v-(S+y)|<c y$，将绝对平方改为上、下两缘各自的延拓之积，同样的共同上盖由[分子 (2)](corner.md)在相邻对数支成立。故上式的两部分对 $v$ 求一次导数至多另付 $C/y$。这里只取固定小相对半径，不穿过原点作单值延拓。

最后 (4) 中 $v\ge S+\epsilon$ 费指数小，由 (3)。其余代 $y=S r/n$，$(S/v)^n\to e^{-r}$。在 $r\le\sqrt n$，$\log^2 n\,D(S+Sr/n,S)$ 一致有界。余段换回 $0\le y\le\epsilon$ 的界及 $e^{-c r}$。支配收敛给 (1) 的常数。此计算使用的是实际低端酉性及交叉的固定转移域，没有要求高能纯弹性。
